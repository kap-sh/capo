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
from ._auth._signers import (
    Signer as Signer,
)
from ._auth._signers import (
    SigV4ASigner as SigV4ASigner,
)
from ._auth._signers import (
    SigV4Signer as SigV4Signer,
)
from ._body import Body as Body
from ._presigned_post import ContentLengthRange as ContentLengthRange
from ._presigned_post import ExactMatch as ExactMatch
from ._presigned_post import PostCondition as PostCondition
from ._presigned_post import PresignedPost as PresignedPost
from ._presigned_post import StartsWith as StartsWith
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
from ._services.async_s3 import AsyncS3Client as AsyncS3Client
from ._services.s3 import S3Client as S3Client
from ._transfer._async import AsyncCopy as AsyncCopy
from ._transfer._async import AsyncDownload as AsyncDownload
from ._transfer._async import AsyncDownloadEvents as AsyncDownloadEvents
from ._transfer._async import AsyncTransferManager as AsyncTransferManager
from ._transfer._async import AsyncUpload as AsyncUpload
from ._transfer._common import DownloadCheckpoint as DownloadCheckpoint
from ._transfer._common import DownloadCheckpointRequest as DownloadCheckpointRequest
from ._transfer._common import Downloaded as Downloaded
from ._transfer._common import DownloadRequest as DownloadRequest
from ._transfer._common import FileDownloadFailed as FileDownloadFailed
from ._transfer._common import FileUploadFailed as FileUploadFailed
from ._transfer._common import TransferConfig as TransferConfig
from ._transfer._common import Transferred as Transferred
from ._transfer._common import UploadCheckpoint as UploadCheckpoint
from ._transfer._common import UploadCheckpointRequest as UploadCheckpointRequest
from ._transfer._common import UploadRequest as UploadRequest
from ._transfer._sync import Copy as Copy
from ._transfer._sync import Download as Download
from ._transfer._sync import DownloadEvents as DownloadEvents
from ._transfer._sync import TransferManager as TransferManager
from ._transfer._sync import Upload as Upload
from .types._unknown import (
    UnknownEvent as UnknownEvent,
)
from .types._unknown import (
    UnknownUnionMember as UnknownUnionMember,
)
