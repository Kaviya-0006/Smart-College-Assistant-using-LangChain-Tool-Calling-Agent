"""
College Assistant
=================
High-level wrapper around AgentExecutor.
Maintains chat history for multi-turn conversations.
"""

from agent.agent_builder import build_agent_executor


class CollegeAssistant:
    """
    Conversational interface for the Smart College Assistant.
    Wraps AgentExecutor and maintains message history across turns.
    """

    def __init__(self):
        print("⏳ Initialising Smart College Assistant AI...", end=" ", flush=True)
        try:
            self.executor = build_agent_executor()
            self.chat_history = []
            print("✅ Ready!\n")
        except Exception as e:
            print(f"\n❌ Initialisation failed: {e}")
            raise

    def chat(self, user_input: str) -> str:
        """
        Send a message to the agent and return its response.

        Args:
            user_input: The student's query as a plain string.

        Returns:
            Agent's response string.
        """
        try:
            result = self.executor.invoke({
                "input": user_input,
                "chat_history": self.chat_history,
            })
            answer = result.get("output", "Sorry, I could not process your request.")

            # Maintain simple conversation history (last 10 exchanges)
            from langchain_core.messages import HumanMessage, AIMessage
            self.chat_history.append(HumanMessage(content=user_input))
            self.chat_history.append(AIMessage(content=answer))
            if len(self.chat_history) > 20:
                self.chat_history = self.chat_history[-20:]

            return answer

        except Exception as e:
            return f"❌ Error processing your request: {e}"
