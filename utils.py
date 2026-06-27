"""
🌍 ECO-SCAN PRO UTILITIES MODULE
================================
Helper functions and utilities for the Biodiversity Monitoring System
"""

import pandas as pd
import numpy as np
from typing import Tuple, List, Dict
import warnings

warnings.filterwarnings('ignore')

class BiodiversityAnalyzer:
    """Core analytics engine for biodiversity assessment"""
    
    @staticmethod
    def calculate_biodiversity_index(df: pd.DataFrame) -> pd.Series:
        """
        Calculate Biodiversity Index using multi-factor analysis
        
        Parameters:
        -----------
        df : pd.DataFrame
            DataFrame with columns: Forest_Percentage, Patch_Count
            
        Returns:
        --------
        pd.Series : Biodiversity Index values (0-100)
        """
        try:
            forest_norm = (df['Forest_Percentage'] / df['Forest_Percentage'].max() * 100).fillna(0)
            patch_norm = ((df['Patch_Count'].max() - df['Patch_Count']) / df['Patch_Count'].max() * 100).fillna(0)
            edge_norm = ((df['Patch_Count'].max() - df['Patch_Count']) / df['Patch_Count'].max() * 100).fillna(0)
            
            biodiversity_index = (forest_norm * 0.4 + patch_norm * 0.35 + edge_norm * 0.25)
            return biodiversity_index.clip(0, 100).fillna(0)
        except Exception as e:
            print(f"Error calculating biodiversity index: {e}")
            return pd.Series([50] * len(df))
    
    @staticmethod
    def assess_risk_level(index_value: float) -> str:
        """
        Categorize biodiversity based on index value
        
        Parameters:
        -----------
        index_value : float
            Biodiversity Index (0-100)
            
        Returns:
        --------
        str : Risk category ('CRITICAL', 'MODERATE', 'HEALTHY')
        """
        if index_value < 30:
            return "🔴 CRITICAL"
        elif index_value < 60:
            return "🟠 MODERATE"
        else:
            return "🟢 HEALTHY"
    
    @staticmethod
    def calculate_fragmentation_metrics(patch_count: int, forest_pct: float) -> Dict:
        """
        Calculate comprehensive fragmentation metrics
        
        Parameters:
        -----------
        patch_count : int
            Number of forest patches
        forest_pct : float
            Forest coverage percentage
            
        Returns:
        --------
        dict : Metrics including risk level, score, and recommendations
        """
        fragmentation_risk = (patch_count / 30) * 100
        deforestation_risk = (100 - forest_pct)
        combined_risk = (fragmentation_risk * 0.6 + deforestation_risk * 0.4)
        combined_risk = min(combined_risk, 100)
        
        if combined_risk < 30:
            risk_level = 'Low'
            emoji = '🟢'
        elif combined_risk < 60:
            risk_level = 'Medium'
            emoji = '🟠'
        else:
            risk_level = 'High'
            emoji = '🔴'
        
        return {
            'risk_level': risk_level,
            'risk_score': combined_risk,
            'emoji': emoji,
            'fragmentation_risk': fragmentation_risk,
            'deforestation_risk': deforestation_risk,
            'patches': patch_count,
            'forest_coverage': forest_pct
        }


class DataValidator:
    """Validate and clean data for analysis"""
    
    @staticmethod
    def validate_csv_structure(df: pd.DataFrame) -> Tuple[bool, List[str]]:
        """
        Validate CSV has required columns
        
        Returns:
        --------
        tuple: (is_valid, missing_columns)
        """
        required_columns = ['Image_Name', 'Forest_Percentage', 'Patch_Count', 'Fragmentation_Risk']
        missing = [col for col in required_columns if col not in df.columns]
        
        return len(missing) == 0, missing
    
    @staticmethod
    def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
        """Fill or handle missing values in dataset"""
        df = df.fillna(df.mean(numeric_only=True))
        return df
    
    @staticmethod
    def normalize_values(series: pd.Series, min_val: float = 0, max_val: float = 100) -> pd.Series:
        """Normalize series to specified range"""
        return ((series - series.min()) / (series.max() - series.min())) * (max_val - min_val) + min_val


class InsightGenerator:
    """Generate AI-powered insights from data"""
    
    @staticmethod
    def generate_insights(df: pd.DataFrame) -> List[str]:
        """
        Generate intelligent ecosystem insights
        
        Parameters:
        -----------
        df : pd.DataFrame
            Dataset for analysis
            
        Returns:
        --------
        list : Generated insights
        """
        insights = []
        
        try:
            # Fragmentation analysis
            high_risk_count = len(df[df['Fragmentation_Risk'] == 'High'])
            total_count = len(df)
            high_risk_pct = (high_risk_count / total_count * 100) if total_count > 0 else 0
            
            if high_risk_pct > 30:
                insights.append(f"🚨 **ALERT**: {high_risk_pct:.1f}% sites at critical fragmentation level")
            elif high_risk_pct > 15:
                insights.append(f"⚠️ **WARNING**: {high_risk_pct:.1f}% of sites showing fragmentation")
            else:
                insights.append(f"✅ **GOOD**: Only {high_risk_pct:.1f}% sites with high fragmentation")
            
            # Forest coverage
            avg_forest = df['Forest_Percentage'].mean()
            if avg_forest > 75:
                insights.append(f"🌲 **EXCELLENT**: {avg_forest:.1f}% forest coverage maintained")
            elif avg_forest > 50:
                insights.append(f"🌳 **MODERATE**: {avg_forest:.1f}% forest coverage - degradation detected")
            else:
                insights.append(f"📉 **CRITICAL**: Only {avg_forest:.1f}% forest - urgent restoration needed")
            
            # Patch analysis
            avg_patches = df['Patch_Count'].mean()
            if avg_patches < 5:
                insights.append(f"✅ **CONNECTIVITY**: Low fragmentation - habitats well-connected")
            elif avg_patches < 15:
                insights.append(f"⚠️ **FRAGMENTATION**: {avg_patches:.1f} patches - habitat corridors recommended")
            else:
                insights.append(f"🚨 **SEVERE**: {avg_patches:.1f} patches - biodiversity at risk")
            
            # Recovery potential
            low_risk_pct = (len(df[df['Fragmentation_Risk'] == 'Low']) / total_count * 100) if total_count > 0 else 0
            if low_risk_pct > 50:
                insights.append(f"💚 **RECOVERY**: {low_risk_pct:.1f}% of area has high restoration potential")
            
        except Exception as e:
            insights.append(f"Note: {str(e)[:60]}")
        
        return insights
    
    @staticmethod
    def generate_recommendations(risk_metrics: Dict) -> List[str]:
        """Generate conservation recommendations based on metrics"""
        recommendations = []
        
        risk_level = risk_metrics['risk_level']
        forest_coverage = risk_metrics['forest_coverage']
        patches = risk_metrics['patches']
        
        if risk_level == 'High':
            recommendations.append("🔴 CRITICAL: Immediate intervention required")
            recommendations.append("• Declare protected zones for critical habitats")
            recommendations.append("• Begin habitat restoration within 3-6 months")
            
        elif risk_level == 'Medium':
            recommendations.append("🟠 MODERATE: Enhanced monitoring recommended")
            recommendations.append("• Establish habitat corridors between patches")
            recommendations.append("• Monitor fragmentation trends quarterly")
            
        else:
            recommendations.append("🟢 HEALTHY: Continue current conservation efforts")
            recommendations.append("• Maintain existing protection status")
            recommendations.append("• Annual biodiversity surveys")
        
        if forest_coverage < 30:
            recommendations.append("• Reforestation program (10,000+ trees/sq.km)")
        
        if patches > 15:
            recommendations.append("• Wildlife corridor development priority")
        
        return recommendations


class ExportManager:
    """Handle data export operations"""
    
    @staticmethod
    def generate_csv_export(df: pd.DataFrame) -> str:
        """Generate CSV export"""
        return df.to_csv(index=False)
    
    @staticmethod
    def generate_json_export(df: pd.DataFrame) -> str:
        """Generate JSON export"""
        return df.to_json(orient='records', indent=2)
    
    @staticmethod
    def get_export_summary(df: pd.DataFrame) -> Dict:
        """Generate summary statistics for export"""
        return {
            'total_sites': len(df),
            'avg_forest_coverage': float(df['Forest_Percentage'].mean()),
            'avg_biodiversity_index': float(df['Biodiversity_Index'].mean()) if 'Biodiversity_Index' in df.columns else 0,
            'high_risk_zones': len(df[df['Fragmentation_Risk'] == 'High']),
            'medium_risk_zones': len(df[df['Fragmentation_Risk'] == 'Medium']),
            'low_risk_zones': len(df[df['Fragmentation_Risk'] == 'Low']),
            'export_timestamp': pd.Timestamp.now().isoformat()
        }


# Convenience functions
def quick_analysis(df: pd.DataFrame) -> Dict:
    """Quick ecosystem analysis"""
    analyzer = BiodiversityAnalyzer()
    
    return {
        'avg_biodiversity': analyzer.calculate_biodiversity_index(df).mean(),
        'insights': InsightGenerator.generate_insights(df),
        'summary': ExportManager.get_export_summary(df)
    }


if __name__ == "__main__":
    print("Eco-Scan Pro Utilities Module")
    print("Import this module to use advanced features")
