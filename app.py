"""
Simple chat exmaple using MCPAgent with built-in conversation memory.

This example demonstrates how to use the MCPAgent with its built-in converstaion history capabilities for 
better contextual  interactions.

"""


import asyncio
from dotenv import load_dotenv
from langchain_groq import ChatGroq 
from langchain_openai import ChatOpenAI

from mcp_use import MCPAgent,MCPClient

import os

async def run_memory_chat():
    """ Run a chat using MCPAgent with built-in conversation memory."""

    #load environment variables
    load_dotenv()

    #config file path - change this to your config file 
    config_path = "browser_mcp.json"

    print("Initializing chat.. ")

    #Create MCP client and agent with memory enabled 
    client=MCPClient.from_config_file(config_path)
    # llm=ChatGroq(model_name="qwen-qwq-32b")
    llm=ChatOpenAI(model="gpt-4.1-mini")

    # Create agent with memory_enabled=True

    agent=MCPAgent(
        llm=llm,
        client=client,
        memory_enabled=True,
        max_steps=5
    )

    print("\n ==== Interactive MCP Chat ====")
    print("Type 'exit' to end the chat.")
    print("Type 'clear' to clear the conversation history.")
    print("=====================\n")

    try:
        #Main chat loop
        while True: 
            #Get user input
            user_input=input("\nYou: ")
            if user_input.lower() == "exit":
                print("Exiting chat..")
                break
            elif user_input.lower() == "clear":
                agent.clear_conversation_history()
                print("Conversation history cleared.")
                continue

            #Get response from agent 

            print("\nAssistant: ", end="", flush=True)

            try:
                #Run the agent with the user input (memory handling is automatic)
                response=await agent.run(user_input)
                print(response)
            except Exception as e:
                print(f"\nError: {e}")
    finally:
        # Clean up 
        if client and client.sessions:
            await client.close_all_sessions()

if __name__ == "__main__":
    asyncio.run(run_memory_chat())