from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from capo_marketplace_reporting._services.async_marketplace_reporting import (
        AsyncMarketplaceReportingClient,
    )
    from capo_marketplace_reporting._services.marketplace_reporting import (
        MarketplaceReportingClient,
    )


class SellerDataset:
    def __init__(self, service: MarketplaceReportingClient) -> None:
        self._service = service


class AsyncSellerDataset:
    def __init__(self, service: AsyncMarketplaceReportingClient) -> None:
        self._service = service
