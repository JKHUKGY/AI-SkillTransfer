"""Behavioral equivalence detector for converted skills.

INDEPENDENT BY DESIGN: this package does NOT import the converter and contains
no conversion logic. It only judges whether two skills (an original and a
converted one) behave equivalently, by running each on the same task prompts
and comparing their outputs. The user invokes it separately for verification.

Requires ANTHROPIC_API_KEY (to run the original) and OPENAI_API_KEY (to run the
converted skill + judge), except in --mock mode which is fully offline.
"""

__version__ = "0.1.0"
