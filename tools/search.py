import re
from collections.abc import Generator
from typing import Any, Optional

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from shinapi import ShinAPI

CHECK_QUERY = "日本"
SEPARATORS = re.compile(r"[,，、\n]+")


def client_of(credentials: dict[str, Any]) -> ShinAPI:
    key = credentials.get("api_key")
    if not key:
        raise ValueError("ShinAPI needs an API key")
    return ShinAPI(str(key))


def listed(value: Any) -> Optional[list[str]]:
    if not value:
        return None
    held = [one.strip() for one in SEPARATORS.split(str(value))]
    return [one for one in held if one] or None


def count_of(value: Any) -> Optional[int]:
    if value is None or value == "":
        return None
    return int(value)


class SearchTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        answer = client_of(self.runtime.credentials).search(
            str(tool_parameters["query"]),
            max_results=count_of(tool_parameters.get("max_results")),
            include_domains=listed(tool_parameters.get("include_domains")),
            exclude_domains=listed(tool_parameters.get("exclude_domains")),
            exclude_text=listed(tool_parameters.get("exclude_text")),
        )
        yield self.create_json_message(dict(answer))
