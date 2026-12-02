"""Generated from Smithy shape ``com.amazonaws.appmonetization#ProductTaxCode``."""

from typing import TypeAlias

"""Product tax code that classifies a PlanPrice so the correct tax treatment applies at invoice time. The value is a code of the form "taas_" + 8 digits, following a taas_AABBXXXX hierarchy: AA = top category, for example, 01 = Cloud; BB = subcategory, for example, 0101 = Cloud Computing / SaaS; XXXX = the specific item/variant. This field is a classification only: the service carries it onto the invoice's billing line items, where it determines the tax treatment at invoice time. The field is optional; when a plan price omits it, the service defaults it to taas_01010002 (SaaS, personal use). Supported tax codes (new values may be added): - taas_01010001 — SaaS, business use: cloud software delivered over the internet and used by a commercial enterprise (B2B). Choose this when the subscriber is a business/organization. - taas_01010002 — SaaS, personal use: cloud software delivered over the internet for personal (consumer / non-business) use. This is the default applied when no code is supplied."""
ProductTaxCode: TypeAlias = str
