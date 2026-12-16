# -*- coding: utf-8 -*-
from senaite.core.tests.layers import BASE_LAYER_FIXTURE
from plone.app.robotframework.testing import REMOTE_LIBRARY_BUNDLE_FIXTURE
from plone.app.testing import (
    applyProfile,
    FunctionalTesting,
    IntegrationTesting,
    PloneSandboxLayer,
)
from plone.testing import z2

import senaite.timeseries
import transaction


class SenaiteTimeseriesLayer(PloneSandboxLayer):

    defaultBases = (BASE_LAYER_FIXTURE,)

    def setUpZope(self, app, configurationContext):
        # Load any other ZCML that is required for your tests.
        # The z3c.autoinclude feature is disabled in the Plone fixture base
        # layer.

        self.loadZCML(package=senaite.timeseries)

    def setUpPloneSite(self, portal):
        applyProfile(portal, "senaite.timeseries:default")
        transaction.commit()


SENAITE_TIMESERIES_FIXTURE = SenaiteTimeseriesLayer()


SENAITE_TIMESERIES_INTEGRATION_TESTING = IntegrationTesting(
    bases=(SENAITE_TIMESERIES_FIXTURE,),
    name="SenaiteTimeseriesLayer:IntegrationTesting",
)


SENAITE_TIMESERIES_FUNCTIONAL_TESTING = FunctionalTesting(
    bases=(SENAITE_TIMESERIES_FIXTURE,),
    name="SenaiteTimeseriesLayer:FunctionalTesting",
)


SENAITE_TIMESERIES_ACCEPTANCE_TESTING = FunctionalTesting(
    bases=(
        SENAITE_TIMESERIES_FIXTURE,
        REMOTE_LIBRARY_BUNDLE_FIXTURE,
        z2.ZSERVER_FIXTURE,
    ),
    name="SenaiteTimeseriesLayer:AcceptanceTesting",
)
