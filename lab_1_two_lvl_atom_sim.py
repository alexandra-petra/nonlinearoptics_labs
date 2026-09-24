import numpy as np
import pandas as pd

def simulate_two_level_atom(intensity, lifetime, total_steps=10000):
    
    p_absorption = intensity * 0.05
    # Вероятность спонтанного излучения (обратно пропорциональна времени жизни)
    p_emission = 1.0 / max(lifetime, 1)
    
    state = 1 # пусть 1 - основное, 2 - возбужденное
    time_in_state_1 = 0
    time_in_state_2 = 0
    absorption_events = 0
    emission_events = 0
    
    np.random.seed(42) 
    
    for _ in range(total_steps):
        if state == 1:
            time_in_state_1 += 1
            
            # Проверяем, произойдет ли поглощение фотона
            
            if np.random.rand() < p_absorption:
                state = 2
                absorption_events += 1
        elif state == 2:
            time_in_state_2 += 1
            
            # Проверяем, произойдет ли спонтанное излучение
            
            if np.random.rand() < p_emission:
                state = 1
                emission_events += 1
                
    pct_state_1 = (time_in_state_1 / total_steps) * 100
    pct_state_2 = (time_in_state_2 / total_steps) * 100
    
    return {
        "Интенсивность лампы (%)": intensity * 100,
        "Время жизни уровня": lifetime,
        "Актов поглощения": absorption_events,
        "Время в основном состоянии (%)": round(pct_state_1, 2),
        "Время в возбужденном состоянии (%)": round(pct_state_2, 2)
    }

# генерируем мини-датасет для разных интенсивностей

results = []
for intensity_val in [0.2, 0.5, 0.8]: # 20%, 50%, 80% интенсивности
    results.append(simulate_two_level_atom(intensity=intensity_val, lifetime=20))

df = pd.DataFrame(results)
df.head()
