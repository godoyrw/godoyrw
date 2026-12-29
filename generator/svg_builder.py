"""SVG Builder — orchestrator connecting config, stats, and templates."""

from generator.templates import galaxy_header, stats_card, tech_stack, projects_constellation


PROJECTS_PER_IMAGE = 3


class SVGBuilder:
    """Builds all SVG assets from config and GitHub data.

    Expects a config dict that has already been through validate_config(),
    which resolves theme defaults and applies missing optional fields.
    """

    def __init__(self, config: dict, stats: dict, languages: dict):
        self.config = config
        self.stats = stats
        self.languages = languages
        self.theme = config["theme"]
        self.galaxy_arms = config.get("galaxy_arms", [])
        self.projects = config.get("projects", [])

    def render_galaxy_header(self) -> str:
        return galaxy_header.render(
            config=self.config,
            theme=self.theme,
            galaxy_arms=self.galaxy_arms,
            projects=self.projects,
        )

    def render_stats_card(self) -> str:
        metrics = self.config["stats"]["metrics"]
        return stats_card.render(
            stats=self.stats,
            metrics=metrics,
            theme=self.theme,
        )

    def render_tech_stack(self) -> str:
        lang_config = self.config.get("languages", {})
        return tech_stack.render(
            languages=self.languages,
            galaxy_arms=self.galaxy_arms,
            theme=self.theme,
            exclude=lang_config.get("exclude", []),
            max_display=lang_config.get("max_display", 8),
        )

    def render_all(self) -> dict:
        """Render every SVG, returning a filename -> content mapping.

        Projects are split into groups of 3, one image each:
        projects-constellation-a.svg, projects-constellation-b.svg, ...
        """
        svgs = {
            "galaxy-header.svg": self.render_galaxy_header(),
            "stats-card.svg": self.render_stats_card(),
            "tech-stack.svg": self.render_tech_stack(),
        }
        starts = range(0, max(len(self.projects), 1), PROJECTS_PER_IMAGE)
        for i, start in enumerate(starts):
            group = self.projects[start:start + PROJECTS_PER_IMAGE]
            svgs[f"projects-constellation-{chr(ord('a') + i)}.svg"] = (
                self.render_projects_constellation(group)
            )
        return svgs

    def render_projects_constellation(self, projects: list = None) -> str:
        return projects_constellation.render(
            projects=self.projects if projects is None else projects,
            galaxy_arms=self.galaxy_arms,
            theme=self.theme,
        )
