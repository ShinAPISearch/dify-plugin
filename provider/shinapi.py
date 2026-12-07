from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError
from shinapi import ShinAPIError

from tools.search import CHECK_QUERY, client_of


class ShinAPIProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        try:
            client_of(credentials).search(CHECK_QUERY, max_results=1)
        except (ShinAPIError, ValueError) as error:
            raise ToolProviderCredentialValidationError(str(error)) from None
