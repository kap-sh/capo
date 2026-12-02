from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from capo_credentialbroker._services.async_credential_broker import (
        AsyncCredentialBrokerClient,
    )
    from capo_credentialbroker._services.credential_broker import (
        CredentialBrokerClient,
    )


class CredentialProviderPool:
    def __init__(self, service: CredentialBrokerClient) -> None:
        self._service = service


class AsyncCredentialProviderPool:
    def __init__(self, service: AsyncCredentialBrokerClient) -> None:
        self._service = service
