from enum import Enum

class ConsentVerificationStatus(str, Enum):
    Verified = "Verified",
    SourceConsent = "Source consent",
    SourceAttested = "SourceAttested",
    Unverified = "Unverified",
    Quarantined = "Quarantined",

