
import random

def generate_sass_idea():
    """
    Generates a random SASS idea.
    """
    # Lists of components for generating ideas
    problem_area = [
        "project management",
        "social media",
        "e-commerce",
        "education",
        "healthcare",
        "finance",
        "fitness",
        "travel",
        "music",
        "real estate",
        "food and beverage",
        "gaming",
    ]

    target_audience = [
        "small businesses",
        "students",
        "developers",
        "artists",
        "teachers",
        "doctors",
        "freelancers",
        "families",
        "musicians",
        "real estate agents",
        "non-profits",
        "startups",
    ]

    monetization_model = [
        "subscription-based",
        "freemium",
        "pay-per-use",
        "one-time purchase",
        "ad-supported",
        "commission-based",
        "usage-based",
    ]

    feature = [
        "with a built-in CRM",
        "with a mobile app",
        "with a strong focus on analytics",
        "with a collaborative feature",
        "with a public API",
        "with a freemium plan",
        "with a focus on ease of use",
    ]

    idea = (
        f"A {random.choice(monetization_model)} SASS for "
        f"{random.choice(problem_area)} targeted at "
        f"{random.choice(target_audience)} "
        f"{random.choice(feature)}."
    )
    return idea

if __name__ == "__main__":
    print("🚀 Behold, your brilliant SASS idea: 🚀")
    print(generate_sass_idea())
    print("Now go build it! 🚀")
