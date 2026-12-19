# -*- coding: utf-8 -*-
import unittest

from senaite.timeseries.extenders.abstractbaseanalysis import (
    time_series_columns_field,
)


class TestTimeSeriesColumns(unittest.TestCase):

    def test_text_columns_must_be_hidden(self):
        field = time_series_columns_field
        column = dict(ColumnType="index", ColumnTitle="Point",
                      ColumnDataType="text", ColumnHide=False)

        class Request(dict):
            form = {"ResultType": "timeseries", field.getName(): [column]}

        self.REQUEST = Request(Request.form)
        validate = field.subfield_validators["ColumnType"]
        self.assertIn("Text columns must be hidden",
                      validate("index", instance=self, field=field))
        self.REQUEST.form[field.getName()][0]["ColumnHide"] = True
        self.assertIs(validate("index", instance=self, field=field), True)
