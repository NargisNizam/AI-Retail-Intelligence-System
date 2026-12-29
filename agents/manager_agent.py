
from agents.data_analyst_agent import analyze_sales
from agents.classification_agent import analyze_complaints
from agents.knowledge_agent import search_knowledge
from agents.recommendation_agent import generate_recommendations


def manager_agent(question):

    question = question.lower()

    print("\nMANAGER AGENT: Analyzing your question...\n")

    # Sales and revenue questions
    if any(word in question for word in [
        "sales", "revenue", "product", "city", "monthly"
    ]):
        print("Manager: Sending request to Data Analyst Agent")
        return analyze_sales()

    # Customer complaints
    elif any(word in question for word in [
        "complaint", "review", "defect", "delivery issue",
        "customer feedback"
    ]):
        print("Manager: Sending request to Classification Agent")
        return analyze_complaints()

    # Policy questions
    elif any(word in question for word in [
        "policy", "return", "refund", "warranty",
        "billing", "delivery time"
    ]):
        print("Manager: Sending request to Knowledge Agent")
        return search_knowledge(question)

    # Recommendations
    elif any(word in question for word in [
        "recommend", "suggestion", "improve", "business"
    ]):
        print("Manager: Sending request to Recommendation Agent")
        return generate_recommendations()

    else:
        return (
            "Manager Agent: Please ask about sales, complaints, "
            "company policies, or business recommendations."
        )


if __name__ == "__main__":

    print("=" * 45)
    print("AI RETAIL INTELLIGENCE SYSTEM")
    print("=" * 45)

    while True:

        question = input("\nAsk your question (type exit to stop): ")

        if question.lower() == "exit":
            print("System stopped.")
            break

        answer = manager_agent(question)

        print("\nSYSTEM RESPONSE:")
        print("-" * 45)
        print(answer)
