from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from capo_payments._services.async_payments import (
        AsyncPaymentsClient,
    )
    from capo_payments._services.payments import PaymentsClient


class PaymentInstrumentResource:
    def __init__(self, service: PaymentsClient) -> None:
        self._service = service


class AsyncPaymentInstrumentResource:
    def __init__(self, service: AsyncPaymentsClient) -> None:
        self._service = service
