import unittest

from scripts.generate_demo_spec_html import render_overview


class TestThemeResolutionRendering(unittest.TestCase):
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

    def test_theme_resolution_precedes_page_overview(self):
        html = render_overview(self._data())
        self.assertLess(html.index("Design Skill 主题设计对账"), html.index("页面总览表"))

    def test_no_theme_capability_reason_is_rendered(self):
        html = render_overview(self._data())
        self.assertIn("当前设计库未提供主题层", html)
        self.assertIn("无 Theme 能力", html)


if __name__ == "__main__":
    unittest.main(verbosity=2)
