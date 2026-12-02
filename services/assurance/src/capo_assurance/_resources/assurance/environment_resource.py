from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from capo_assurance._services.assurance import (
        AssuranceClient,
    )
    from capo_assurance._services.async_assurance import (
        AsyncAssuranceClient,
    )


class EnvironmentResource:
    def __init__(self, service: AssuranceClient) -> None:
        self._service = service


class AsyncEnvironmentResource:
    def __init__(self, service: AsyncAssuranceClient) -> None:
        self._service = service
