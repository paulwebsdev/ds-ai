import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from paul_ai.render import frame_times,new_render_job,validate_render_job

class RenderContractTests(unittest.TestCase):
    def test_frame_schedule(self): self.assertEqual(frame_times(1,4),[0,.25,.5,.75])
    def test_frame_cap(self): self.assertEqual(len(frame_times(60,60,100)),100)
    def test_rejects_invalid_duration(self):
        with self.assertRaises(ValueError): frame_times(0,24)
    def test_rejects_invalid_fps(self):
        with self.assertRaises(ValueError): frame_times(1,0)
    def test_new_render_job(self): self.assertEqual(new_render_job("p","m")["quality"],"draft")
    def test_rejects_oversized_render(self):
        job=new_render_job("p","m"); job["width"]=4000
        with self.assertRaisesRegex(ValueError,"dimensions"): validate_render_job(job)
    def test_rejects_unknown_quality(self):
        job=new_render_job("p","m"); job["quality"]="ultra"
        with self.assertRaisesRegex(ValueError,"quality"): validate_render_job(job)

if __name__=="__main__": unittest.main()
