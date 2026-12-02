from odoo.api import Environment
from odoo.models import Model
from ..custom_models.metadata import Metadata
from ..utils.employee import get_subordinates


class DashboardMetadataService:

    def __init__(self, env: Environment):
        self.env = env
        self.model = env["pkf.timesheet.project"]
        self.model_entry = env["pkf.timesheet.time.entry"]
        self.model_employee = env["hr.employee"]

    def get_projects(self) -> list[dict]:
        return self.model.search_projects_by_user()

    def get_entries(self) -> Model:
        employees = get_subordinates(self.env)

        return self.model_entry.search([("employee_id", "in", [1])])
        # return self.model_entry.search([("employee_id", "in", employees.ids)])

    def _parse_entries(self, entries: Model) -> list[dict]:
        return [
            {
                "id": e.id,
                "date": e.date,
                "display_name": e.display_name,
                "hours": e.hours,
                "note": e.note,
                "employee": {"id": e.employee_id.id, "name": e.employee_id.name},
                "project": {
                    "id": e.project_id.id,
                    "code": e.project_id.code,
                    "name": e.project_id.name,
                    "manager": {
                        "id": e.project_id.manager_id.id,
                        "name": e.project_id.manager_id.name,
                    },
                },
            }
            for e in entries
        ]

    def _parse_projects(self, entries: Model, entries_data: list[Model]) -> list[dict]:

        projects = {}
        entries_by_id = {entry.id: entry for entry in entries_data}

        for entry in entries:
            project = entry.project_id

            if not project:
                continue

            projects.setdefault(
                project.id,
                {
                    "id": project.id,
                    "name": project.name,
                    "code": project.code,
                    "total_hours": 0,
                    "entries": [],
                },
            )

            p = projects[project.id]
            p["entries"].append(entries_by_id[entry.id])
            p["total_hours"] += entry.hours

        return list(projects.values())

    def _parse_employee(self, employees: Model) -> list[dict]:
        return [
            {"id": e.id, "name": e.name, "display_name": e.display_name}
            for e in employees
        ]

    def get(self) -> Metadata:
        entries = self.get_entries()
        employees = get_subordinates(self.env)
        return Metadata(
            projects=self._parse_projects(entries, entries),
            entries=self._parse_entries(entries),
            total_hours=sum(entries.mapped("hours")),
            subordinates=self._parse_employee(employees),
        )

    def get_dict(self) -> dict:
        return self.get().to_dict()
