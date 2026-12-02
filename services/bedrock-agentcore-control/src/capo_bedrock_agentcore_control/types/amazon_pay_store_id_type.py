"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#AmazonPayStoreIdType``."""

from typing import TypeAlias

"""Amazon Pay client store id, e.g. amzn1.application-oa2-client.<hex>. Non-sensitive, stored as a plain attribute. The merchant shares this as the "client store Id"; the model keeps a single storeId field for it."""
AmazonPayStoreIdType: TypeAlias = str
