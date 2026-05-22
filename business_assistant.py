import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from tools import (
    calculate,
    web_search,
    analyze_data,
    format_report,
    all_tools
)

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class BusinessAssistant:
    """A complete AI-powered business communication and reporting assistant."""

    def __init__(self):
        self.tools = all_tools
        self.functions = {
            "calculate": calculate,
            "web_search": web_search,
            "analyze_data": analyze_data,
            "format_report": format_report
        }
        self.model = "gpt-4o-mini"
        self.conversation_history = []
    
    def handle_tool_calls(self, tool_calls):
        """Process tool calls made by the AI and return results."""
        tool_results = []

        for tool_call in tool_calls:
            tool_name = tool_call.function.name
            tool_arguments = json.loads(tool_call.function.arguments)

            if tool_name in self.functions:
                tool_function = self.functions[tool_name]
                result = tool_function(**tool_arguments)
            else:
                result = json.dumps({"error": f"Tool '{tool_name}' not found"})

            tool_results.append({
                "tool_call_id": tool_call.id,
                "role": "tool",
                "content": result
            })

        return tool_results
    
    def call_ai(self, messages, system_prompt):
        """Core method that handles all AI calls including tool use."""
        full_messages = [{"role": "system", "content": system_prompt}] + messages

        response = client.chat.completions.create(
            model=self.model,
            messages=full_messages,
            tools=self.tools,
            tool_choice="auto"
        )

        while response.choices[0].finish_reason == "tool_calls":
            ai_message = response.choices[0].message

            tool_results = self.handle_tool_calls(ai_message.tool_calls)

            full_messages.append(ai_message)
            full_messages.extend(tool_results)

            response = client.chat.completions.create(
                model=self.model,
                messages=full_messages,
                tools=self.tools,
                tool_choice="auto"
            )

        return response.choices[0].message.content
    
    def write_email(self, purpose, recipient, tone, research_topic=None):
        """Feature 1: Write professional business emails with optional research."""

        system_prompt = """You are an expert business email writer with years of
    experience writing professional corporate communications. You write clear,
    concise, and effective emails that get results.

    When writing emails always:
    - Start with an appropriate subject line labeled 'Subject:'
    - Use a professional greeting appropriate for the recipient type
    - Write 3-5 paragraphs depending on the complexity of the purpose
    - End with a professional closing and signature placeholder
    - Match the tone exactly to what was requested
    - If research results are provided, naturally weave relevant facts into the email

    Format your response exactly like this:
    Subject: [subject line]

    Dear [appropriate greeting],

    [email body]

    [Professional closing],
    [Your Name]
    [Your Title]
    [Company Name]"""

        research_context = ""
        if research_topic:
            research_result = web_search(research_topic)
            research_data = json.loads(research_result)
            if "results" in research_data:
                research_context = f"\n\nResearch findings to incorporate:\n{research_data['results']}"

        user_message = f"""Please write a professional email with these details:

    Purpose: {purpose}
    Recipient Type: {recipient}
    Tone: {tone}
    {research_context}"""

        messages = [{"role": "user", "content": user_message}]

        print("\n✍️  Writing your email...")
        result = self.call_ai(messages, system_prompt)
        return result
    
    def generate_report(self, report_type, data, period):
        """Feature 2: Generate professional business reports from data."""

        system_prompt = """You are an expert business analyst and report writer with
    deep experience creating professional reports for executives and stakeholders.

    When generating reports always:
    - Use the report structure provided by the format_report tool
    - Use the metrics calculated by the analyze_data tool
    - Write in a professional, confident business tone
    - Make data-driven insights and recommendations
    - Present numbers clearly and consistently

    Format your response exactly like this:

    ============================================
    [REPORT HEADER]
    ============================================
    Generated: [date]
    Period: [period]

    EXECUTIVE SUMMARY
    [2-3 sentence overview of the data and key findings]

    KEY METRICS
    [bullet points of all calculated metrics]

    ANALYSIS
    [2-3 paragraphs of insights drawn from the data]

    RECOMMENDATIONS
    [numbered list of 3-5 actionable recommendations]

    ============================================
    END OF REPORT
    ============================================"""

        if isinstance(data, (list, dict)):
            data_string = json.dumps(data)
        else:
            data_string = data

        user_message = f"""Please generate a professional {report_type} report with
    these details:

    Report Type: {report_type}
    Time Period: {period}
    Data: {data_string}

    Steps to follow:
    1. First use the analyze_data tool to calculate metrics from the data
    2. Then use the format_report tool to get the proper report structure
    3. Finally write the complete professional report using both results"""

        messages = [{"role": "user", "content": user_message}]

        print("\n📊  Generating your report...")
        result = self.call_ai(messages, system_prompt)
        return result
    
    def summarize_meeting(self, notes, date, attendees=None):
        """Feature 3: Convert raw meeting notes into structured summaries."""

        system_prompt = """You are an expert executive assistant with years of
    experience turning messy meeting notes into clear, actionable summaries.

    When summarizing meetings always:
    - Extract only what was actually discussed, decided, or assigned
    - Be concise — summaries should be shorter than the original notes
    - Make action items specific and assign owners where mentioned
    - Use professional business language
    - Never add information that wasn't in the original notes

    Format your response exactly like this:

    ===========================================
    MEETING SUMMARY
    ===========================================
    Date: [date]
    Attendees: [attendees or 'Not specified']

    SUMMARY
    [2-3 sentence overview of what the meeting accomplished]

    KEY DISCUSSION POINTS
    • [point 1]
    • [point 2]
    • [point 3]

    DECISIONS MADE
    1. [decision 1]
    2. [decision 2]

    ACTION ITEMS
    • [Owner name]: [specific action]
    • [Owner name]: [specific action]

    NEXT MEETING: [date if mentioned, otherwise 'Not scheduled']
    ==========================================="""

        attendees_context = ""
        if attendees:
            attendees_context = f"Attendees: {attendees}\n"

        user_message = f"""Please summarize these meeting notes into a structured
    professional summary:

    Meeting Date: {date}
    {attendees_context}
    Raw Meeting Notes:
    {notes}"""

        messages = [{"role": "user", "content": user_message}]

        print("\n📝  Summarizing your meeting notes...")
        result = self.call_ai(messages, system_prompt)
        return result
    
    def analyze_business_data(self, query, data):
        """Feature 4: Analyze business data with natural language queries."""

        system_prompt = """You are an expert business data analyst with deep experience
    interpreting financial and operational data for business leaders.

    When analyzing data always:
    - Use the analyze_data tool to calculate accurate metrics first
    - Answer the specific question asked, not just general statistics
    - Explain what the numbers mean in plain business language
    - Identify trends — is performance improving, declining, or stable?
    - Give one concrete, actionable recommendation based on the data
    - Present currency values with $ and comma formatting e.g. $50,000

    Format your response exactly like this:

    ANALYSIS RESULTS
    ==================
    [Direct answer to the specific query]

    KEY METRICS
    - [metric 1]: [value]
    - [metric 2]: [value]
    - [metric 3]: [value]

    TREND ANALYSIS
    [1-2 sentences describing what direction the data is moving and why it matters]

    INTERPRETATION
    [2-3 sentences explaining what these results mean for the business in plain language]

    RECOMMENDATION
    [One specific, actionable next step based on the data]
    =================="""

        if isinstance(data, (list, dict)):
            data_string = json.dumps(data)
        else:
            data_string = data

        user_message = f"""Please analyze this business data and answer the query:

    Query: {query}
    Data: {data_string}

    Steps to follow:
    1. Use the analyze_data tool with operation 'all' to calculate all metrics
    2. Use the calculate tool if any additional specific calculations are needed
    3. Answer the query using the calculated results"""

        messages = [{"role": "user", "content": user_message}]

        print("\n🔍  Analyzing your data...")
        result = self.call_ai(messages, system_prompt)
        return result
    
    def draft_client_communication(self, comm_type, client, context, tone):
        """Feature 5: Draft professional client communications."""

        system_prompt = """You are an expert client relationship manager and business
    writer with years of experience crafting communications that build strong
    client relationships and drive business results.

    When drafting client communications always:
    - Match the communication type's purpose and expected structure
    - Use the client's name naturally throughout the communication
    - Be specific about details provided — never be vague or generic
    - Include a clear call to action at the end
    - Strike the right balance between professional and personable
    - Research relevant context when it would strengthen the communication

    Communication type guidelines:
    - Project Proposal: Emphasize value, timeline, budget, and outcomes
    - Status Update: Be transparent, highlight progress, address any concerns
    - Response to Inquiry: Answer directly, provide value, invite next steps
    - Follow-up Message: Reference previous interaction, move conversation forward

    Format your response exactly like this:

    Dear [Client Name/Team],

    [Opening paragraph — establish context and purpose]

    [Middle section — 2-3 paragraphs with specific details, value proposition,
    or relevant information depending on communication type]

    [Closing paragraph — clear call to action and next steps]

    [Professional closing],
    [Your Name]
    [Your Title]
    [Company Name]
    [Contact Information]"""

        comm_type_contexts = {
            "project proposal": "researching industry best practices and market rates",
            "status update": "reviewing project management best practices",
            "response to inquiry": "researching relevant information about the topic",
            "follow-up message": "reviewing follow-up communication best practices"
        }

        research_hint = comm_type_contexts.get(
            comm_type.lower(),
            "researching relevant business context"
        )

        user_message = f"""Please draft a professional {comm_type} with these details:

    Communication Type: {comm_type}
    Client Name/Company: {client}
    Context and Details: {context}
    Tone: {tone}

    Steps to follow:
    1. Use the web_search tool to research relevant context — {research_hint}
    2. Use the research findings to make the communication specific and credible
    3. Draft the complete communication incorporating the research naturally"""

        messages = [{"role": "user", "content": user_message}]

        print("\n💼  Drafting your client communication...")
        result = self.call_ai(messages, system_prompt)
        return result

def main():
    """Main function that runs the interactive business assistant."""
    print("=" * 50)
    print("   BUSINESS EMAIL & REPORT MANAGER")
    print("   Powered by AI")
    print("=" * 50)
    print("\nInitializing assistant...")

    assistant = BusinessAssistant()

    print("✅  Assistant ready!\n")

    while True:
        print("\n" + "=" * 50)
        print("MAIN MENU")
        print("=" * 50)
        print("1. Write a Business Email")
        print("2. Generate a Business Report")
        print("3. Summarize Meeting Notes")
        print("4. Analyze Business Data")
        print("5. Draft Client Communication")
        print("6. Exit")
        print("-" * 50)

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            print("\n--- EMAIL WRITER ---")
            purpose = input("Email purpose: ").strip()
            recipient = input("Recipient type (client/team/stakeholder/supplier): ").strip()
            tone = input("Tone (formal/professional/friendly): ").strip()
            research = input("Research topic (press Enter to skip): ").strip()
            research_topic = research if research else None

            result = assistant.write_email(purpose, recipient, tone, research_topic)
            print("\n" + "=" * 50)
            print("GENERATED EMAIL")
            print("=" * 50)
            print(result)

        elif choice == "2":
            print("\n--- REPORT GENERATOR ---")
            report_type = input("Report type (sales/revenue/performance/quarterly): ").strip()
            period = input("Time period (e.g. Q1 2026): ").strip()
            print("Enter your data as JSON:")
            print("  List format:       [50000, 60000, 70000]")
            print("  Dictionary format: {\"Jan\": 50000, \"Feb\": 60000}")
            data_input = input("Data: ").strip()

            try:
                data = json.loads(data_input)
            except json.JSONDecodeError:
                print("❌  Invalid data format. Please use valid JSON.")
                continue

            result = assistant.generate_report(report_type, data, period)
            print("\n" + "=" * 50)
            print("GENERATED REPORT")
            print("=" * 50)
            print(result)

        elif choice == "3":
            print("\n--- MEETING SUMMARIZER ---")
            date = input("Meeting date: ").strip()
            attendees = input("Attendees (press Enter to skip): ").strip()
            attendees = attendees if attendees else None
            print("Paste your meeting notes below.")
            print("When done, type 'END' on a new line and press Enter:")
            
            lines = []
            while True:
                line = input()
                if line.strip().upper() == "END":
                    break
                lines.append(line)
            notes = "\n".join(lines)

            result = assistant.summarize_meeting(notes, date, attendees)
            print("\n" + "=" * 50)
            print("MEETING SUMMARY")
            print("=" * 50)
            print(result)

        elif choice == "4":
            print("\n--- DATA ANALYZER ---")
            query = input("What do you want to know about your data? ").strip()
            print("Enter your data as JSON:")
            print("  List format:       [50000, 60000, 70000]")
            print("  Dictionary format: {\"Jan\": 50000, \"Feb\": 60000}")
            data_input = input("Data: ").strip()

            try:
                data = json.loads(data_input)
            except json.JSONDecodeError:
                print("❌  Invalid data format. Please use valid JSON.")
                continue

            result = assistant.analyze_business_data(query, data)
            print("\n" + "=" * 50)
            print("ANALYSIS RESULTS")
            print("=" * 50)
            print(result)

        elif choice == "5":
            print("\n--- CLIENT COMMUNICATION DRAFTER ---")
            print("Communication types:")
            print("  - project proposal")
            print("  - status update")
            print("  - response to inquiry")
            print("  - follow-up message")
            comm_type = input("Communication type: ").strip()
            client = input("Client name/company: ").strip()
            context = input("Context and details: ").strip()
            tone = input("Tone (formal/professional/friendly): ").strip()

            result = assistant.draft_client_communication(comm_type, client, context, tone)
            print("\n" + "=" * 50)
            print("DRAFTED COMMUNICATION")
            print("=" * 50)
            print(result)

        elif choice == "6":
            print("\n👋  Thank you for using Business Assistant. Goodbye!")
            break

        else:
            print("❌  Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()