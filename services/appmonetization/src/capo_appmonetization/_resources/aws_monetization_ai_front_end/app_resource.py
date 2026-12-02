from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from capo_appmonetization._services.app_monetization import (
        AppMonetizationClient,
    )
    from capo_appmonetization._services.async_app_monetization import (
        AsyncAppMonetizationClient,
    )


class AppResource:
    def __init__(self, service: AppMonetizationClient) -> None:
        self._service = service


class AsyncAppResource:
    def __init__(self, service: AsyncAppMonetizationClient) -> None:
        self._service = service
