# backend/osint/engine/registry.py

from backend.osint.modules.domain_intel import DomainIntelModule
from backend.osint.modules.email_breach import EmailBreachModule
from backend.osint.modules.ip_reputation import IPReputationModule
from backend.osint.modules.username_intel import UsernameIntelModule
from backend.osint.modules.social_presence import SocialPresenceModule
from backend.osint.modules.darkweb_exposure import DarkWebExposureModule
from backend.osint.modules.darkweb_discovery import DarkWebDiscoveryModule


MODULE_REGISTRY = {
    # Core OSINT entities
    "domain": DomainIntelModule,
    "email": EmailBreachModule,
    "ip": IPReputationModule,
    "username": UsernameIntelModule,

    # Phase-1 enrichment
    "social": SocialPresenceModule,

    # Dark web (kept intentionally separate)
    "darkweb_exposure": DarkWebExposureModule,
    "darkweb_discovery": DarkWebDiscoveryModule,
}
