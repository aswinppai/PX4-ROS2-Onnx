import cv2
import numpy as np
import onnxruntime as ort

class BullseyeProcessor:
    def __init__(self, target_index, min_confidence=0.5, net_width=480, net_height=480, **kwargs):
        self.target_index = int(target_index)
        self.min_confidence = float(min_confidence)
        self.net_w = net_width
        self.net_h = net_height

        self.session = ort.InferenceSession("best_480_int8.onnx", providers=["CPUExecutionProvider"])
        self.input_name = self.session.get_inputs()[0].name

    def start(self):
        print("ONNX processor started")

    def detect_bullseye(self, image):
        if image is None:
            return (None, [])

        H, W = image.shape[:2]

        img = cv2.resize(image, (self.net_w, self.net_h))
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img = img.astype(np.float32) / 255.0
        img = np.transpose(img, (2, 0, 1))
        img = np.expand_dims(img, axis=0)

        outputs = self.session.run(None, {self.input_name: img})
        preds = outputs[0][0]

        best_target = None
        best_conf = 0
        all_dets = []

        for det in preds:
            if len(det) < 6:
                continue

            x1, y1, x2, y2, conf, cls = det[:6]
            conf = float(conf)
            cls = int(cls)

            if conf < self.min_confidence:
                continue

            x1 = int(x1 * W / self.net_w)
            y1 = int(y1 * H / self.net_h)
            x2 = int(x2 * W / self.net_w)
            y2 = int(y2 * H / self.net_h)

            all_dets.append((cls, (x1, y1, x2, y2), conf))

            if cls == self.target_index and conf > best_conf:
                best_conf = conf
                cx = int((x1 + x2) / 2)
                cy = int((y1 + y2) / 2)
                r = int(min(x2 - x1, y2 - y1) / 2)
                best_target = (cx, cy, max(1, r))

        return (best_target, all_dets)

    def shutdown(self):
        print("ONNX processor shutdown")
