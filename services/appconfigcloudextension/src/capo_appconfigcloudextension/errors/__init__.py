from __future__ import annotations

from ._base import (
    AppConfigCloudExtensionError as AppConfigCloudExtensionError,
)
from ._base import (
    DeserializationError as DeserializationError,
)
from ._base import (
    SerializationError as SerializationError,
)
from ._base import (
    ServiceError as ServiceError,
)
from ._base import (
    UnknownServiceError as UnknownServiceError,
)
from ._base import (
    WaiterFailedError as WaiterFailedError,
)
from ._base import (
    WaiterTimeoutError as WaiterTimeoutError,
)
from .access_denied_exception import AccessDeniedException as AccessDeniedException
from .bad_gateway_exception import BadGatewayException as BadGatewayException
from .internal_server_exception import (
    InternalServerException as InternalServerException,
)
from .loop_detected_exception import LoopDetectedException as LoopDetectedException
from .request_entity_too_large_exception import (
    RequestEntityTooLargeException as RequestEntityTooLargeException,
)
from .service_unavailable_exception import (
    ServiceUnavailableException as ServiceUnavailableException,
)
from .throttling_exception import ThrottlingException as ThrottlingException
from .upgrade_required_exception import (
    UpgradeRequiredException as UpgradeRequiredException,
)
from .validation_exception import ValidationException as ValidationException
