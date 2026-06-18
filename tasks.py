from crewai import Task
from tools import tool
from agent import researcher, writer

# Research Task
research_task = Task(
    description=(
        "Identify the next big trend in {topic}."
        "Focus on identifying pros and cons and the overall narrative"
        "Your final report should clearly articulate the key points,"
        "its market oppunities, and potential risks."
    ),
    expected_output="A Comperehensive 3 paragraphs long report on the latest AI trends.",
    #tools=[tool],
    agent=researcher,
)

# Writer Task
write_task = Task(
    description=(
        "Compose an insightful article on {topic}."
        "Focus on the latest trends and how it's impacting the undustry."
        "This article should be easy to understand, engaging and positive"
    ),
    expected_output="A 4 paragraphs article on {topic} advancements formated as markdown",
    #tools=[tool],
    agent=writer,
    async_execution=False,
    output_file = 'new-blog-post.md' # Example of output customization
)