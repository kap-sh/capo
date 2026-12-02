"""Generated from Smithy shape ``com.amazonaws.apiportal#Host``."""

from typing import TypeAlias

"""A discovered API's front-door hostname (e.g. an ALB, CloudFront, or API Gateway DNS name), bounded by the DNS name limit (RFC 1035). Usually literal, but may contain placeholders: <*> - stands for one dot-separated part of the hostname. When 10 or more hosts differ only in that part, they fold into one, e.g. a.example.com, b.example.com, ... become "<*>.example.com". Deeper levels fold the same way ("<*>.<*>.example.com"). The registrable domain never folds. <ip> - an IP-literal host."""
Host: TypeAlias = str
