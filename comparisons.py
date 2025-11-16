#!/usr/bin/env python3
"""
Comparison Workflow with Comparison Tools
Agent helps users compare different financial scenarios
"""

import os
from typing import TypedDict, Annotated, Sequence
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage

# Import comparison tools and agent
from comparison_tools import get_comparison_tools
from comparison_agent import create_comparison_agent


# Define the state for our graph
class ComparisonState(TypedDict):
    """State of the comparison agent containing messages"""
    messages: Annotated[Sequence[BaseMessage], add_messages]


def comparison_agent_node(state: ComparisonState) -> ComparisonState:
    """
    Node that uses Comparison Agent with bound comparison tools.
    The agent decides which comparison to use and extracts parameters.
    """
    messages = state["messages"]
    last_message = messages[-1]
    
    print(f"\n📝 User input: {last_message.content}")
    
    # Create agent with comparison tools bound
    tools = get_comparison_tools()
    comp_agent = create_comparison_agent(tools=tools)
    
    # Let the agent decide
    response = comp_agent.compare(last_message.content)
    
    # Return updated state with agent's response
    return {"messages": [response]}


def should_continue(state: ComparisonState):
    """
    Determine if we should continue to tools or end.
    """
    messages = state["messages"]
    last_message = messages[-1]
    
    # If there are tool calls, continue to tools node
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"
    # Otherwise, we're done (agent is asking for more info or providing results)
    return "end"


def create_graph() -> StateGraph:
    """
    Create and return the Comparison workflow.
    Flow: agent -> tools (if needed) -> END
    """
    # Get comparison tools and create ToolNode
    tools = get_comparison_tools()
    tool_node = ToolNode(tools)
    
    # Create the graph
    workflow = StateGraph(ComparisonState)
    
    # Add nodes
    workflow.add_node("agent", comparison_agent_node)
    workflow.add_node("tools", tool_node)  # ToolNode handles execution automatically
    
    # Set entry point
    workflow.set_entry_point("agent")
    
    # Add conditional edges
    workflow.add_conditional_edges(
        "agent",
        should_continue,
        {
            "tools": "tools",  # If agent calls tools, go to tools node
            "end": END  # Otherwise, end
        }
    )
    
    # After tools execute, END
    workflow.add_edge("tools", END)
    
    # Compile the graph
    return workflow.compile()


def run_comparison(query: str, silent: bool = False):
    """
    Run the comparison agent with a query.
    
    Args:
        query: The user's comparison request
        silent: If True, suppress print statements (for API use)
    
    Returns:
        Dictionary with comparison results or error
    """
    import json
    from langchain_core.messages import ToolMessage
    
    if not silent:
        print("=" * 60)
        print("🔍 Financial Comparison Agent")
        print("=" * 60)
    
    # Create the graph
    graph = create_graph()
    
    # Initial state
    initial_state = {
        "messages": [HumanMessage(content=query)]
    }
    
    # Run the agent
    result = graph.invoke(initial_state)
    
    # Look for ToolMessage in the messages (this contains the comparison results)
    for message in reversed(result["messages"]):
        if isinstance(message, ToolMessage):
            # Tool messages contain the structured comparison data
            content = message.content
            
            # Parse the JSON string if it's a string
            if isinstance(content, str):
                try:
                    parsed_content = json.loads(content)
                    if not silent:
                        print(f"\n📊 Comparison Results: {json.dumps(parsed_content, indent=2)}")
                    return parsed_content
                except json.JSONDecodeError:
                    if not silent:
                        print(f"\n💬 Result: {content}")
                    return {"response": content}
            elif isinstance(content, dict):
                if not silent:
                    print(f"\n📊 Comparison Results: {content}")
                return content
    
    # If no tool message found, check the final message
    final_message = result["messages"][-1]
    
    # Check if it's a tool result with structured data
    if hasattr(final_message, 'content'):
        content = final_message.content
        
        # If content is a string, try to parse it or return as is
        if isinstance(content, str):
            if not silent:
                print(f"\n💬 Agent: {content}")
            return {"response": content}
        # If it's already structured data (from tool), return it
        elif isinstance(content, dict):
            if not silent:
                print(f"\n📊 Results: {content}")
            return content
    
    return {"error": "No valid response from agent"}


def main():
    """
    Main function to run the comparison agent interactively.
    """
    print("\n👋 Welcome to Financial Comparison Agent!")
    print("I can help you compare:")
    print("  • Different mortgage rates")
    print("  • Different loan terms (15 vs 30 years)")
    print("  • Different income levels for affordability")
    print("  • Different down payment amounts\n")
    
    while True:
        query = input("\n💬 What would you like to compare? (or 'quit' to exit): ").strip()
        
        if query.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Goodbye!")
            break
        
        if not query:
            continue
        
        try:
            run_comparison(query)
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")


if __name__ == "__main__":
    main()
