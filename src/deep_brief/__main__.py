from deep_brief.agent import build_agent


def main() -> None:
    agent = build_agent()
    result = agent.invoke(
        {"messages": [{"role": "user", "content": "What is current time in Europe/London?"}]}
    )
    for m in result["messages"]:
        print(type(m).__name__, ": ", m.content or getattr(m, "tool_calls", ""))


if __name__ == "__main__":
    main()