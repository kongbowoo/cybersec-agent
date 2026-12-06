import argparse
import asyncio

from cybersec_agent.agent import run_agent


def main():
    parser = argparse.ArgumentParser(description="CyberSec Agent CLI")
    parser.add_argument("task", help="Natural-language security analysis task")
    args = parser.parse_args()
    print(asyncio.run(run_agent(args.task)))


if __name__ == "__main__":
    main()
