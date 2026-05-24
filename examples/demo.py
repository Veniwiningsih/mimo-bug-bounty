#!/usr/bin/env python3
"""
Demo: MIMO Bug Bounty
Run: python examples/demo.py
"""
import asyncio
import os
from src.core.engine import BugBountyEngine


async def main():
    print("=" * 60)
    print(f"  MIMO Bug Bounty — Demo")
    print("=" * 60)

    engine = BugBountyEngine(api_key=os.getenv("MIMO_API_KEY", "demo-key"))

    # Example input
    test_input = "Hello, this is a demo input for MIMO Bug Bounty"
    print(f"\nInput: {test_input}")
    print("\nProcessing...")

    result = await engine.process({"input": test_input})

    print(f"\nStatus: {result['status']}")
    print(f"Answer: {result.get('answer', 'N/A')}")
    print(f"Model: {result.get('model', 'N/A')}")
    print("\n" + "=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
