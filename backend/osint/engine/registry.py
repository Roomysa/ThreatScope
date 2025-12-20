from backend.osint.modules.email_breach import EmailBreachModule
from backend.osint.modules.username_intel import UsernameIntelModule
from backend.osint.modules.ip_reputation import IPReputationModule
from backend.osint.modules.domain_intel import DomainIntelModule


MODULE_REGISTRY = {
    "email": EmailBreachModule,
    "username": UsernameIntelModule,
    "ip": IPReputationModule,
    "domain": DomainIntelModule,
}
