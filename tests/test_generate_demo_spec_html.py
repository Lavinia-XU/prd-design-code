import unittest

from scripts.generate_demo_spec_html import render_overview


class TestOverviewRendering(unittest.TestCase):
    def _data(self):
        return {
            "title": "主题渲染测试",
            "designContext": {
                "themeResolution": {
                    "status": "resolved",
                    "catalogs": [{
                        "skillId": "common-design",
                        "skillType": "common-design",
                        "indexRef": "common-design/SKILL.md#theme-index",
                        "themes": [],
                        "noThemeCapabilityReason": "当前设计库未提供主题层",
                    }],
                    "sweep": [],
                    "effectiveThemes": [],
                },
                "themeContracts": [],
            },
            "overview": {"summary": "测试", "pageOverview": []},
            "navigation": [],
            "codingGuide": {},
        }

    def test_theme_resolution_is_not_rendered_in_developer_spec(self):
        html = render_overview(self._data())
        self.assertNotIn("Design Skill 主题设计对账", html)
        self.assertNotIn("当前设计库未提供主题层", html)

    def test_page_overview_remains_rendered(self):
        html = render_overview(self._data())
        self.assertIn("页面总览表", html)


if __name__ == "__main__":
    unittest.main(verbosity=2)
