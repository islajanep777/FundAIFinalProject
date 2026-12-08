import unittest
import pandas as pd
from src.tutor import AITutor, ROOT, FALLBACK, NO_MATCH, DEFAULT_CONFIG
from src.rules import detect_error

class TutorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tutor = AITutor(config=DEFAULT_CONFIG)

    def test_dataset_hints(self):
        for row in self.tutor.dataset.to_dict('records'):
            for level in (1,2,3):
                with self.subTest(id=row['id'],level=level):
                    hint, _ = self.tutor.get_hint(row['problem'],row['wrong_step'],level)
                    self.assertEqual(hint,row[f'hint_{level}'])

    def test_unseen(self):
        for problem,step,label in [('Solve 47x + 29 = 555','47x = 555 + 29','inverse_add'),
                ('Differentiate x^33','33x^33','derivative_power'),('Add 2/3 + 3/4','5/7','fraction_add'),
                ('Check if x equals 123 in Python','if x = 123:','comparison')]:
            with self.subTest(problem=problem): self.assertEqual(self.tutor.predict(problem,step),label)

    def test_correct_or_unknown(self):
        for problem,step in [('Solve 7x + 3 = 31','7x = 31 - 3'),('Differentiate x^8','8x^7'),
                ('Simplify x^2 * x^2','x^4'),('Expand 1(x + 3)','1x + 3'),
                ('Solve 2x = 4','x = 4 - 2'),('Integrate x^2','x^3'),('Check if x equals 5 in Python','if X = 5:')]:
            with self.subTest(problem=problem,step=step): self.assertEqual(self.tutor.predict(problem,step),NO_MATCH)

    def test_answer_request(self):
        self.assertEqual(self.tutor.get_hint('Solve 2x + 5 = 15','Give me the answer')[0],FALLBACK)

    def test_input_validation(self):
        self.assertEqual(self.tutor.get_hint('','')[1],'Input needed')
        self.assertEqual(self.tutor.get_hint('x'*501,'x')[1],'Input too long')
        self.assertEqual(self.tutor.get_hint('x','x',4)[1],'Invalid hint level')

    def test_split_disjoint(self):
        e = pd.read_csv(ROOT/'dataset/evaluation.csv',dtype=str,keep_default_na=False)
        sets = [set(zip(self.tutor.dataset.problem,self.tutor.dataset.wrong_step))]
        self.assertEqual(len(sets[0]),len(self.tutor.dataset))
        for split in ('validation','test'):
            d = e[e.split==split]; sets.append(set(zip(d.problem,d.step)))
        for i in range(len(sets)):
            for j in range(i): self.assertFalse(sets[i]&sets[j])

    def test_wrong_values_not_verified(self):
        self.assertIsNone(detect_error('Solve 7x + 3 = 31','7x = 99 + 3'))
        self.assertEqual(self.tutor.predict('Solve 7x + 3 = 31','7x = 99 + 3'),NO_MATCH)

    def test_selected_config_demo_examples(self):
        tutor = AITutor()
        for problem,step in [('Solve 7x + 3 = 31','7x = 31 + 3'),('Differentiate x^8','8x^8'),
                             ('Add 2/3 + 3/4','5/7'),('Check if x equals 12 in Python','if x = 12:')]:
            self.assertNotEqual(tutor.get_hint(problem,step)[0],FALLBACK)

    def test_baseline_vs_hybrid(self):
        self.assertEqual(self.tutor.predict('Solve 2x + 5 = 15','2x = 15 + 5','baseline'),'inverse_add')
        self.assertEqual(self.tutor.predict('Solve 2x + 5 = 15','2x = 15 - 5','hybrid'),NO_MATCH)

if __name__=='__main__': unittest.main()
