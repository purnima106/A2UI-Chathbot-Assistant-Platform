"""Chat processing pipeline.

Orchestrates: analyze -> anonymize -> LLM -> format -> restore
"""
from ..guardrails.presidio_analyzer import PresidioAnalyzer
from ..guardrails.presidio_anonymizer import PresidioAnonymizer
from ..llm.llm_client import LLMClient
from ..a2ui.ui_formatter import UIFormatter
from ..a2ui.ui_validator import UIValidator


class ChatPipeline:
    def __init__(self):
        self.analyzer = PresidioAnalyzer()
        self.anonymizer = PresidioAnonymizer()
        self.llm = LLMClient()
        self.formatter = UIFormatter()

    async def process(self, message: str) -> dict:
        # 1) Detect PII
        entities = self.analyzer.analyze(message)

        # 2) Anonymize input for the LLM
        redacted = self.anonymizer.anonymize(message, entities)

        # 3) Call LLM (prompt can include instructions to output JSON)
        prompt = f"Convert the user message into a single A2UI JSON object. Message:\n\n{redacted}\n\nRespond with JSON containing 'component_type' and 'data' fields."
        llm_out = await self.llm.generate(prompt)

        # 4) Format/normalize the LLM output
        a2ui = self.formatter.format(llm_out)

        # 5) Restore any placeholders in the structured response
        restored = self.anonymizer.restore(a2ui)

        # 6) Validate UI type, schema and perform final safety checks
        validator = UIValidator()
        validated = validator.validate(restored)

        return validated
