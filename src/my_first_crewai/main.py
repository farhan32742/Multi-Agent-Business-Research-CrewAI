#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from my_first_crewai.crew import MyFirstCrewai

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """
    inputs = {
        'startup_idea': 'A platform that connects local farmers directly with consumers to sell fresh produce.',
    }

    try:
        MyFirstCrewai().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


