from odoo.models import AbstractModel
from .dashboard_metadata import DashboardMetadataService


class DashboardService(AbstractModel):
    _name = "pkf.timesheet.dashboard.service"
    _description = "PKF - Timesheete Dashboard Service"

    def get_metadata(self):
        return DashboardMetadataService(self.sudo().env).get_dict()
