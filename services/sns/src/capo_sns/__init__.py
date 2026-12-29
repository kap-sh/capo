from __future__ import annotations

from . import _iter as _iter
from . import _protocol as _protocol
from ._auth._identity import Credentials as Credentials
from ._auth._identity import Identity as Identity
from ._auth._providers import (
    AssumeRoleCredentialsProvider as AssumeRoleCredentialsProvider,
)
from ._auth._providers import (
    AssumeRoleError as AssumeRoleError,
)
from ._auth._providers import (
    CachedProvider as CachedProvider,
)
from ._auth._providers import (
    ChainedProvider as ChainedProvider,
)
from ._auth._providers import (
    CredentialProcessError as CredentialProcessError,
)
from ._auth._providers import (
    CredentialsProvider as CredentialsProvider,
)
from ._auth._providers import (
    EnvCredentialsProvider as EnvCredentialsProvider,
)
from ._auth._providers import (
    IdentityNotFound as IdentityNotFound,
)
from ._auth._providers import (
    IdentityProvider as IdentityProvider,
)
from ._auth._providers import (
    MissingDependencyError as MissingDependencyError,
)
from ._auth._providers import (
    ProcessCredentialsProvider as ProcessCredentialsProvider,
)
from ._auth._providers import (
    ProfileCredentialsProvider as ProfileCredentialsProvider,
)
from ._auth._providers import (
    SsoCredentialsProvider as SsoCredentialsProvider,
)
from ._auth._providers import (
    SSOError as SSOError,
)
from ._auth._providers import (
    StaticAwsCredentialsProvider as StaticAwsCredentialsProvider,
)
from ._auth._providers import (
    WebIdentityCredentialsProvider as WebIdentityCredentialsProvider,
)
from ._auth._signers import Signer as Signer
from ._auth._signers import SigV4Signer as SigV4Signer
from ._body import Body as Body
from ._message_verifier import AsyncSNSMessageVerifier as AsyncSNSMessageVerifier
from ._message_verifier import Notification as Notification
from ._message_verifier import SNSMessage as SNSMessage
from ._message_verifier import SNSMessageVerifier as SNSMessageVerifier
from ._message_verifier import SubscriptionConfirmation as SubscriptionConfirmation
from ._message_verifier import UnsubscribeConfirmation as UnsubscribeConfirmation
from ._services._pipeline import (
    AsyncOperationOptions as AsyncOperationOptions,
)
from ._services._pipeline import (
    AsyncOperationRequest as AsyncOperationRequest,
)
from ._services._pipeline import (
    AsyncOperationResponse as AsyncOperationResponse,
)
from ._services._pipeline import (
    OperationOptions as OperationOptions,
)
from ._services._pipeline import (
    OperationRequest as OperationRequest,
)
from ._services._pipeline import (
    OperationResponse as OperationResponse,
)
from ._services.async_sns import AsyncSNSClient as AsyncSNSClient
from ._services.sns import SNSClient as SNSClient
from .types._unknown import (
    UnknownEvent as UnknownEvent,
)
from .types._unknown import (
    UnknownUnionMember as UnknownUnionMember,
)
