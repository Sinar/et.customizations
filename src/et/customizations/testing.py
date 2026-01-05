# -*- coding: utf-8 -*-
from plone.app.testing import applyProfile
from plone.app.testing import FunctionalTesting
from plone.app.testing import IntegrationTesting
from plone.app.testing import PLONE_FIXTURE
from plone.app.testing import PloneSandboxLayer

import et.customizations


class EtCustomizationsLayer(PloneSandboxLayer):

    defaultBases = (PLONE_FIXTURE,)

    def setUpZope(self, app, configurationContext):
        # Load any other ZCML that is required for your tests.
        # The z3c.autoinclude feature is disabled in the Plone fixture base
        # layer.
        import plone.app.dexterity

        self.loadZCML(package=plone.app.dexterity)
        import plone.restapi

        self.loadZCML(package=plone.restapi)
        self.loadZCML(package=et.customizations)

    def setUpPloneSite(self, portal):
        applyProfile(portal, "et.customizations:default")


ET_CUSTOMIZATIONS_FIXTURE = EtCustomizationsLayer()


ET_CUSTOMIZATIONS_INTEGRATION_TESTING = IntegrationTesting(
    bases=(ET_CUSTOMIZATIONS_FIXTURE,),
    name="EtCustomizationsLayer:IntegrationTesting",
)


ET_CUSTOMIZATIONS_FUNCTIONAL_TESTING = FunctionalTesting(
    bases=(ET_CUSTOMIZATIONS_FIXTURE,),
    name="EtCustomizationsLayer:FunctionalTesting",
)
