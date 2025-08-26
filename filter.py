import json
import numpy as np

class Filter:
    def __init__(self, filter_name, json_path='filters.json'):
        try:
            with open(json_path, 'r') as f:
                filters = json.load(f)
                if filter_name not in filters:
                    raise ValueError(f"Filtro '{filter_name}' não encontrado em {json_path}")
                
                filter_spec = filters[filter_name]
                self.mask = np.array(filter_spec['mask'])
                self.bias = filter_spec['bias']
                self.activation_name = filter_spec['activation']
                
                if filter_name.startswith('box') or filter_name.startswith('gaussian'):
                    self.mask = self.mask / np.sum(self.mask)

        except (FileNotFoundError, json.JSONDecodeError, ValueError) as e:
            print(f"Erro ao carregar o filtro: {e}")
            exit()

    def _apply_activation(self, value):
        if self.activation_name == 'relu':
            return np.maximum(0, value)
        return value

    def apply_correlation(self, image_data):
        height, width, channels = image_data.shape
        mask_height, mask_width = self.mask.shape

        pad_h_start = (mask_height - 1) // 2
        pad_h_end = mask_height // 2
        pad_w_start = (mask_width - 1) // 2
        pad_w_end = mask_width // 2

        filtered_image = np.zeros_like(image_data)

        for c in range(channels):
            for i in range(pad_h_start, height - pad_h_end):
                for j in range(pad_w_start, width - pad_w_end):
                    
                    region = image_data[i - pad_h_start : i + pad_h_end + 1, j - pad_w_start : j + pad_w_end + 1, c]
                    
                    correlation_sum = np.sum(region * self.mask)
                    
                    activated_value = self._apply_activation(correlation_sum + self.bias)
                    filtered_image[i, j, c] = activated_value
        
        return filtered_image