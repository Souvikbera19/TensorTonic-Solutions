import numpy as np
import math
def adam_step(
    param: list,
    grad: list,
    m: list,
    v: list,
    t: int,
    lr: float = 1e-3,
    beta1: float = 0.9,
    beta2: float = 0.999,
    eps: float = 1e-8,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Returns (param_new, m_new, v_new) as NumPy arrays.
    """
    # Write code here
    param_new,m_new,v_new = [],[],[]
    for i in range(len(param)):
        m_t = beta1*m[i] + (1-beta1)*grad[i]
        v_t = beta2*v[i] + (1-beta2)*grad[i]*grad[i]
        m_t_n = m_t/(1-beta1**t)
        v_t_n = v_t/(1-beta2**t)
        theta = param[i] - lr*(m_t_n/(math.sqrt(v_t_n)+eps))

        param_new.append(theta)
        m_new.append(m_t)
        v_new.append(v_t)
    return np.array(param_new),np.array(m_new),np.array(v_new)
        
    pass