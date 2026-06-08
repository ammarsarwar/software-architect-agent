from graph import graph
from pathlib import Path


OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)


def save_report(project_name, report):

    safe_name = (
        project_name.lower()
        .replace(" ", "_")
        .replace("/", "_")
    )

    output_file = OUTPUT_DIR / f"{safe_name}.md"

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(report)

    return output_file


def main():

    print("=" * 60)
    print("Software Architect Agent")
    print("=" * 60)

    print("\nType 'exit' to quit")

    while True:

        idea = input("\nSoftware Idea: ")

        if idea.lower() == "exit":
            break

        print("\nGenerating architecture...\n")

        result = graph.invoke(
            {
                "idea": idea,
                "requirements": "",
                "architecture": "",
                "database_design": "",
                "backend_design": "",
                "frontend_design": "",
                "deployment_plan": "",
                "final_report": ""
            }
        )

        report = result["final_report"]

        output_file = save_report(
            idea,
            report
        )

        print("\n" + "=" * 60)
        print("FINAL REPORT")
        print("=" * 60)

        print(report[:3000])

        if len(report) > 3000:
            print("\n[Output Truncated In Console]")
            print("Open the saved file for the full report.")

        print(f"\nSaved To: {output_file}")


if __name__ == "__main__":
    main()