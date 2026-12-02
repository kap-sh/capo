from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from capo_backup_external._services.async_backup_external import (
        AsyncBackupExternalClient,
    )
    from capo_backup_external._services.backup_external import (
        BackupExternalClient,
    )


class ResourceProvider:
    def __init__(self, service: BackupExternalClient) -> None:
        self._service = service


class AsyncResourceProvider:
    def __init__(self, service: AsyncBackupExternalClient) -> None:
        self._service = service
