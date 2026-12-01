import pytest
import mobile.imgcrop as mod

CASES = [
    ("crp_image_space", (1,)),
    ("crp_bound_constrain", (1,)),
    ("crp_rotate_ratio", (1,)),
    ("crp_sampling_same", (1,)),
    ("crp_buffer_reuse", (1,)),
    ("crp_export_match", (1,)),
    ("load_imgcrop", (1,)),
    ("build_imgcrop", (1,)),
    ("render_imgcrop", (1,)),
    ("validate_imgcrop", (1,)),
    ("metrics_imgcrop", (1,)),
    ("audit_imgcrop", (1,)),
    ("fallback_imgcrop", (1,)),
    ("determinism_imgcrop", (1,)),
    ("replay_imgcrop", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
