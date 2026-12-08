"""Structural and editorial checks for the 2026/2027 unified Studium edition."""
from __future__ import annotations

import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

OFFICIAL_CODES = {
    "mecanica-fluidos": "0710311",
    "tecnologia-aeroespacial": "0710312",
    "estructuras-aeroespaciales": "0710321",
    "mecanica-vuelo": "0710325",
    "turbomaquinas": "0710340",
    "materiales-mantenimiento-motores": "0710341",
    "motores-cohete": "0710342",
}


class UnifiedEdition2026Tests(unittest.TestCase):
    def test_all_seven_subjects_have_official_ule_2026_guide_records(self):
        for slug, code in OFFICIAL_CODES.items():
            path = ROOT / "books" / slug / "bibliography" / "guia-docente-ule-2026-2027.json"
            self.assertTrue(path.is_file(), f"Missing official guide JSON for {slug}")
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(data["course"]["code"], code, slug)
            self.assertEqual(data["course"]["credits_ects"], 6, slug)
            self.assertEqual(data["methodologies"]["total_hours"], 150, slug)

    def test_motores_cohete_has_36_distinct_problems_and_6_distinct_exams(self):
        scripts_dir = str(ROOT / "books/motores-cohete/scripts")
        if scripts_dir not in sys.path:
            sys.path.insert(0, scripts_dir)
        spec = importlib.util.spec_from_file_location(
            "rocket_pb_test", ROOT / "books/motores-cohete/scripts/problem_bank.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        bank = mod.bank()
        self.assertEqual(len(bank), 36)
        self.assertEqual(len({p["title"] for p in bank}), 36)
        exams = mod.exams()
        self.assertEqual(len(exams), 6)
        all_exam_titles = [q["title"] for ex in exams for q in ex]
        self.assertEqual(len(all_exam_titles), 30)
        self.assertEqual(len(set(all_exam_titles)), 30)

    def test_spanish_decimal_normalizer_preserves_code_tikz_and_refs(self):
        spec = importlib.util.spec_from_file_location(
            "dec_norm", ROOT / "scripts/normalize-spanish-decimals.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        sample = (
            r"\begin{document}" "\n"
            r"La gravedad es 9.81 m/s y $g_0 = 9.80665\,\mathrm{m/s^2}$." "\n"
            r"Véase la Figura 3.2 y CS-E 510 o Parte 21.A.121 y S1.2." "\n"
            r"\includegraphics[width=0.85\linewidth]{fig-1.2.pdf}" "\n"
            r"\begin{tikzpicture}\draw (0.5,1.2) -- (2.5,3.4);\end{tikzpicture}" "\n"
            r"\begin{lstlisting}x = 3.14159\end{lstlisting}" "\n"
            r"\label{eq:1.2}\url{https://example.org/v1.2/doc}" "\n"
            r"\end{document}" "\n"
        )
        out = mod.normalize_tex(sample)
        self.assertIn("La gravedad es 9,81 m/s y $g_0 = 9{,}80665\\,\\mathrm{m/s^2}$.", out)
        self.assertIn("Figura 3.2", out)
        self.assertIn("Parte 21.A.121", out)
        self.assertIn("S1.2", out)
        self.assertIn(r"\includegraphics[width=0.85\linewidth]{fig-1.2.pdf}", out)
        self.assertIn(r"\draw (0.5,1.2) -- (2.5,3.4);", out)
        self.assertIn("x = 3.14159", out)
        self.assertIn(r"\label{eq:1.2}\url{https://example.org/v1.2/doc}", out)


if __name__ == "__main__":
    unittest.main()
