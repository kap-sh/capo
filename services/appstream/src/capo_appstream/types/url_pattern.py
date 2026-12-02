"""Generated from Smithy shape ``com.amazonaws.appstream#UrlPattern``."""

from typing import TypeAlias

"""<p>A glob pattern using wildcards (* for zero or more characters, ? for exactly one character) to match URLs for redirection rules. The pattern must begin with a supported scheme prefix — http://, https://, ftp://, sftp://, or mailto: — and cannot contain whitespace, commas, semicolons, or angle brackets; maximum length 2048 characters. Valid examples: https://*.example.com, , sftp://files.example.com/*, mailto:*@example.com. Invalid examples: *.example.com (no scheme), https://exam ple.com (contains whitespace), empty string.</p>"""
UrlPattern: TypeAlias = str
