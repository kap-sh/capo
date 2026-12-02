"""Generated from Smithy shape ``com.amazonaws.continuum#RepositoryName``."""

from typing import TypeAlias

"""The repository's slash-separated path: two or more segments. A GitHub repository is exactly owner/repository (e.g. acme/payments-api). For an organization-scoped integration, the owner segment must match the integration's GitHub organization (validated at environment creation time). For a personal-account integration, the owner segment is the personal GitHub username and is not validated. A GitLab project is its full path, which may be nested in subgroups (e.g. acme/platform/payments-api). It must be the project targeted by a Project integration or a project under the group targeted by a Group integration. The pattern only bounds the alphabet and requires two or more segments; it admits a segment led by `.`, `_` or `-` because GitHub repository names can start that way (e.g. acme/.github). The service applies the provider rules when it creates or updates an environment: a GitHub repository must have exactly two segments, and every segment of a GitLab path must start with a letter or digit, so `.` and `..` segments are rejected."""
RepositoryName: TypeAlias = str
