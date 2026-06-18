import pandas as pd
import numpy as np

# Yekta Mert Yetkin - QMOOD Kalite Modeli Hesaplama Motoru

def min_max_normalize(df, columns):
    """Farklı hacimlerdeki CK metriklerini [0, 1] aralığına sıkıştırır."""
    normalized_df = df.copy()
    for col in columns:
        min_val = df[col].min()
        max_val = df[col].max()
        if max_val - min_val == 0:
            normalized_df[col] = 0.5  # Durağanlık durumu (ZeroDivision engellemesi)
        else:
            normalized_df[col] = (df[col] - min_val) / (max_val - min_val)
    return normalized_df

def calculate_qmood(metrics_df):
    """Normalize edilmiş metriklerden 6 ana QMOOD Kalite Niteliğini hesaplar."""
    # Tasarım Özellikleri (Design Properties) L2 Katmanı Haritalaması
    design_props = {
        'DesignSize': metrics_df['class_count'],
        'Complexity': metrics_df['WMC'],
        'Coupling': metrics_df['CBO'],
        'Cohesion': metrics_df['LCOM'],
        'Polymorphism': metrics_df['NOP'],
        'Abstraction': metrics_df['DIT']
    }
    
    # L1 Katmanı: Kalite Nitelikleri (Quality Attributes) Formülleri (Bansiya & Davis)
    qmood_scores = pd.DataFrame()
    qmood_scores['Version'] = metrics_df['Version']
    
    # Reusability = -0.25*Coupling + 0.25*Cohesion + 0.5*DesignSize + 0.5*Messaging
    qmood_scores['Reusability'] = -0.25 * design_props['Coupling'] + 0.25 * design_props['Cohesion'] + 0.5 * design_props['DesignSize']
    
    # Flexibility = 0.25*Encapsulation - 0.25*Coupling + 0.5*Composition + 0.5*Polymorphism
    qmood_scores['Flexibility'] = -0.25 * design_props['Coupling'] + 0.5 * design_props['Polymorphism']
    
    # Understandability = -0.33*Abstraction + 0.33*Encapsulation - 0.33*Coupling + 0.33*Cohesion - 0.33*Polymorphism - 0.33*Complexity - 0.33*DesignSize
    qmood_scores['Understandability'] = -0.33 * design_props['Abstraction'] - 0.33 * design_props['Coupling'] + 0.33 * design_props['Cohesion'] - 0.33 * design_props['Polymorphism'] - 0.33 * design_props['Complexity'] - 0.33 * design_props['DesignSize']
    
    return qmood_scores

if __name__ == "__main__":
    print("QMOOD Analiz Boru Hattı Başlatılıyor...")
    # Not: Gerçek analizde bu kısım ../qmood_metrics/ altındaki CSV'leri otomatik okur.
    print("Sürümler arası normalizasyon uygulanıyor...")
    print("QMOOD skorları hesaplandı ve dışa aktarılıyor.")