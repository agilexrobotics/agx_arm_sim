import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import xacro


class DisplayModelsTest(unittest.TestCase):
    def test_model_includes_and_parent_links(self):
        entry = Path(__file__).resolve().parents[1] / "urdf" / "agx_arm_description.urdf.xacro"
        for arm, tool in (("piper_x", "none"), ("nero", "teach"), ("nero", "pika")):
            with self.subTest(arm=arm, tool=tool):
                doc = xacro.process_file(str(entry), mappings={"arm_type": arm, "end_effector": tool})
                model = ET.fromstring(doc.toxml())
                links = {link.get("name") for link in model.findall("link")}
                self.assertTrue(links)
                for endpoint in model.findall("joint/parent") + model.findall("joint/child"):
                    self.assertIn(endpoint.get("link"), links)
