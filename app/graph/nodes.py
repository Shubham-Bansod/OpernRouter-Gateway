
from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate

from app.config import (
    CLASSIFIER_MODEL,
    BASIC_MODEL,
    MEDIUM_MODEL,
    ADVANCED_MODEL
)

from app.services.llm_service import get_llm


# Structured classifier response
class QueryAnalysis(BaseModel):

    complexity: str = Field(
        description="SIMPLE, MODERATE or COMPLEX"
    )

    confidence: float = Field(
        ge=0,
        le=1,
        description="Confidence score between 0 and 1"
    )

    reason: str


# Node 1: Analyze query
def analyze_query(state):

    classifier = get_llm(CLASSIFIER_MODEL)

    structured_classifier = classifier.with_structured_output(
        QueryAnalysis
    )

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            Classify the user's query.

            SIMPLE:
            Basic definitions, greetings, simple questions.

            MODERATE:
            Comparisons, coding examples, standard debugging.

            COMPLEX:
            System design, advanced debugging,
            architecture and multi-step reasoning.

            Classify based on actual reasoning required,
            not just query length.
            """
        ),
        ("human", "{query}")
    ])

    chain = prompt | structured_classifier

    result = chain.invoke({
        "query": state["query"]
    })

    return {
        "complexity": result.complexity,
        "confidence": result.confidence,
        "reason": result.reason
    }


# Node 2: Select model
def route_model(state):

    complexity = state["complexity"]

    if state["confidence"] < 0.65:
        tier = "MEDIUM"
        model = MEDIUM_MODEL

    elif complexity == "SIMPLE":
        tier = "BASIC"
        model = BASIC_MODEL

    elif complexity == "MODERATE":
        tier = "MEDIUM"
        model = MEDIUM_MODEL

    else:
        tier = "ADVANCED"
        model = ADVANCED_MODEL

    return {
        "selected_model": model,
        "selected_tier": tier
    }


# Node 3: Generate answer
def generate_answer(state):

    llm = get_llm(state["selected_model"])

    response = llm.invoke(state["query"])

    return {
        "answer": response.content,
        "escalation_count": state.get(
            "escalation_count", 0
        )
    }
