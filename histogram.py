import numpy as np

class HistogramOperations:

    def histogram(self, data, bins=256): 
        hist = np.zeros(bins, dtype=int)
        for pixel in data:
            if 0 <= pixel < bins:
                hist[int(pixel)] += 1 
        return hist

    def cumsum(self, hist):
        cdf = np.zeros_like(hist, dtype=int) 
        cdf[0] = hist[0]
        for i in range(1, len(hist)):
            cdf[i] = cdf[i-1] + hist[i]
        return cdf

    def histogram_expansion(self, image_data):
        expanded_image = np.zeros_like(image_data)
        for c in range(image_data.shape[2]):
            channel = image_data[:, :, c]
            min_val = np.min(channel)
            max_val = np.max(channel)
            
            if max_val == min_val:
                expanded_image[:, :, c] = channel
            else:
                expanded_image[:, :, c] = 255 * (channel - min_val) / (max_val - min_val)
        return expanded_image
    
    def global_histogram_equalization(self, image_data):
        height, width, channels = image_data.shape
        equalized_image = np.zeros_like(image_data)
        
        for c in range(channels):
            channel = image_data[:, :, c]
            
            hist = self.histogram(channel.flatten())
            cdf = self.cumsum(hist)
            cdf_normalized = cdf.astype(np.float64)
            
            cdf_min = np.min(cdf_normalized[cdf_normalized > 0])
            cdf_max = np.max(cdf_normalized)
            
            if cdf_max > cdf_min:
                cdf_normalized = (cdf_normalized - cdf_min) * 255.0 / (cdf_max - cdf_min)
                cdf_normalized = np.clip(cdf_normalized, 0, 255)
            
            pixel_values = np.clip(channel, 0, 255).astype(int)
            equalized_image[:, :, c] = cdf_normalized[pixel_values]
        
        return equalized_image
    
    def local_histogram_equalization(self, image_data, window_size=(30, 30)):
            height, width, channels = image_data.shape
            m, n = window_size
            pad_m_start = (m - 1) // 2
            pad_m_end = m // 2
            pad_n_start = (n - 1) // 2
            pad_n_end = n // 2

            equalized_image = np.copy(image_data)
            
            for c in range(channels):
                for i in range(pad_m_start, height - pad_m_end):
                    for j in range(pad_n_start, width - pad_n_end):
                        window = image_data[i - pad_m_start : i + pad_m_end + 1, j - pad_n_start : j + pad_n_end + 1, c]
                        
                        # --- SOLUTION: ADD THIS CHECK ---
                        # If the window is uniform, there's nothing to equalize.
                        if np.min(window) == np.max(window):
                            # The pixel's value remains unchanged.
                            # equalized_image[i, j, c] is already correct from np.copy()
                            continue # Skip to the next pixel

                        # --- REST OF YOUR CODE IS FINE ---
                        hist = self.histogram(window.flatten())
                        cdf = self.cumsum(hist)
                        cdf_normalized = cdf.astype(np.float64)
                        
                        cdf_min = np.min(cdf_normalized[cdf_normalized > 0])
                        cdf_max = np.max(cdf_normalized)
                        
                        if cdf_max > cdf_min:
                            cdf_normalized = (cdf_normalized - cdf_min) * 255.0 / (cdf_max - cdf_min)
                            cdf_normalized = np.clip(cdf_normalized, 0, 255)
                        
                        pixel_value = int(np.clip(image_data[i, j, c], 0, 255))
                        mapped_value = cdf_normalized[pixel_value]
                        
                        equalized_image[i, j, c] = mapped_value
            
            return equalized_image