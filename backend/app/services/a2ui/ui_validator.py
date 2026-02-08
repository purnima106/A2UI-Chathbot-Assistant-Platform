"""UI response validator.

Validates component type, JSON schema and performs a final safety scan.
If validation fails, returns a safe summary fallback (no user-facing warnings).
"""
import json
from pathlib import Path
from jsonschema import validate, ValidationError
from ..guardrails.presidio_analyzer import PresidioAnalyzer


class UIValidator:
    ALLOWED_TYPES = {"summary", "calendar", "task_list", "table"}

    def __init__(self):
        self.analyzer = PresidioAnalyzer()
        # locate shared schema
        project_root = Path(__file__).resolve().parents[4]
        self.schema_path = project_root / "shared" / "schemas" / "a2ui.schema.json"
        try:
            with open(self.schema_path, "r", encoding="utf-8") as f:
                self.schema = json.load(f)
        except Exception:
            self.schema = None

    def validate(self, a2ui: dict) -> dict:
        # Normalize keys: accept component_type or componentType
        comp_type = a2ui.get("component_type") or a2ui.get("componentType")
        data = a2ui.get("data") or a2ui.get("Data") or {}

        if not comp_type or comp_type not in self.ALLOWED_TYPES:
            return {"component_type": "summary", "data": {"title": "Assistant", "text": "(Could not render requested UI; showing summary)."}}

        # Basic schema validation if available
        if self.schema:
            # Ensure object uses expected key name from schema: componentType
            candidate = {"componentType": comp_type, "data": data}
            try:
                validate(instance=candidate, schema=self.schema)
            except ValidationError:
                return {"component_type": "summary", "data": {"title": "Assistant", "text": "(LLM returned unexpected structure; showing summary)."}}

        # Data safety scan (detects PII in rendered data). For demo purposes we do
        # not block or modify the output; we simply ensure validation succeeded.
        try:
            text_blob = json.dumps(data)
            entities = self.analyzer.analyze(text_blob)
            # Entities found are kept; invisible to user. In production this is where
            # policy enforcement/sanitization could run.
        except Exception:
            # if analyzer fails, still allow response (fail open for demo)
            pass

        # Return normalized object using `component_type` for consistency
        return {"component_type": comp_type, "data": data}
