# -*- coding: utf-8 -*-
"""Setup tests for this package."""
from plone import api
from plone.app.testing import setRoles, TEST_USER_ID
from senaite.timeseries.testing import (
    SENAITE_TIMESERIES_INTEGRATION_TESTING  # noqa: E501,
)

import unittest


try:
    from Products.CMFPlone.utils import get_installer
except ImportError:
    get_installer = None


class TestSetup(unittest.TestCase):
    """Test that senaite.timeseries is properly installed."""

    layer = SENAITE_TIMESERIES_INTEGRATION_TESTING

    def setUp(self):
        """Custom shared utility setup for tests."""
        self.portal = self.layer['portal']
        if get_installer:
            self.installer = get_installer(self.portal, self.layer['request'])
        else:
            self.installer = api.portal.get_tool('portal_quickinstaller')

    def test_profile_upgrades(self):
        setRoles(self.portal, TEST_USER_ID, ["Manager"])
        setup = self.portal.portal_setup
        profile = "senaite.timeseries:default"
        fti = self.portal.portal_types["AnalysisRequest"]
        self.assertIn("Attachment", fti.allowed_content_types)
        for source in ("1000", "1001"):
            fti.allowed_content_types = tuple(
                t for t in fti.allowed_content_types if t != "Attachment")
            setup.setLastVersionForProfile(profile, (source,))
            setup.upgradeProfile(profile)
            self.assertEqual(setup.getLastVersionForProfile(profile), ("1002",))
            self.assertEqual(fti.allowed_content_types.count("Attachment"), 1)

    def test_coa_range_flags(self):
        import json
        from senaite.timeseries.utils import format_timeseries

        class Analysis(object):
            ResultsRange = {"min": "0", "max": "6"}

        rows = json.loads(format_timeseries(Analysis(), '[[0,6,6.1,"ND"]]'))
        self.assertEqual([cell["OOR"] for cell in rows[0]],
                         [False, False, True, False])
        self.assertEqual(rows[0][-1]["val"], "ND")

    def test_product_installed(self):
        """Test if senaite.timeseries is installed."""
        self.assertTrue(self.installer.isProductInstalled(
            'senaite.timeseries'))

    def test_browserlayer(self):
        """Test that ISenaiteTimeseriesLayer is registered."""
        from senaite.timeseries.interfaces import (
            ISenaiteTimeseriesLayer)
        from plone.browserlayer import utils
        self.assertIn(
            ISenaiteTimeseriesLayer,
            utils.registered_layers())


class TestUninstall(unittest.TestCase):

    layer = SENAITE_TIMESERIES_INTEGRATION_TESTING

    def setUp(self):
        self.portal = self.layer['portal']
        if get_installer:
            self.installer = get_installer(self.portal, self.layer['request'])
        else:
            self.installer = api.portal.get_tool('portal_quickinstaller')
        roles_before = api.user.get_roles(TEST_USER_ID)
        setRoles(self.portal, TEST_USER_ID, ['Manager'])
        self.installer.uninstallProducts(['senaite.timeseries'])
        setRoles(self.portal, TEST_USER_ID, roles_before)

    def test_product_uninstalled(self):
        """Test if senaite.timeseries is cleanly uninstalled."""
        self.assertFalse(self.installer.isProductInstalled(
            'senaite.timeseries'))

    def test_browserlayer_removed(self):
        """Test that ISenaiteTimeseriesLayer is removed."""
        from senaite.timeseries.interfaces import \
            ISenaiteTimeseriesLayer
        from plone.browserlayer import utils
        self.assertNotIn(
            ISenaiteTimeseriesLayer,
            utils.registered_layers())
