from __future__ import annotations
from typing import List, Dict, Optional

import medspacy
from medspacy.ner import TargetRule

def build_nlp():
    nlp = medspacy.load()

    # Target matcher rules (expand as needed)
    target_matcher = nlp.get_pipe("medspacy_target_matcher")
    rules = [
        TargetRule("pneumonia", "PROBLEM"),
        TargetRule("diabetes mellitus", "PROBLEM", pattern=[{"LOWER":"diabetes"},{"LOWER":{"IN":["mellitus"]}, "OP":"?"}]),
        TargetRule("hypertension", "PROBLEM"),
        TargetRule("atrial fibrillation", "PROBLEM", pattern=[{"LOWER":{"IN":["atrial","a-fib","afib"]}}, {"LOWER":{"IN":["fibrillation"]}, "OP":"?"}]),
        TargetRule("warfarin", "MEDICATION"),
        TargetRule("metformin", "MEDICATION"),
        TargetRule("insulin", "MEDICATION"),
        TargetRule("CT scan", "TEST"),
        TargetRule("MRI", "TEST"),
    ]
    target_matcher.add(rules)

    return nlp
