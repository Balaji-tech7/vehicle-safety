import cv2

class HumanDetector:
    def __init__(self, confidence=0.75):
        self.confidence = confidence
        self.hog = cv2.HOGDescriptor()
        self.hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

    def detect(self, frame):
        if frame is None:
            return False, frame, 0.0

        out = frame.copy()
        resized = cv2.resize(frame, (320, 240))
        boxes, weights = self.hog.detectMultiScale(
            resized, winStride=(4,4), padding=(8,8), scale=1.05
        )

        human = False
        best = 0.0

        sx = frame.shape[1] / 320
        sy = frame.shape[0] / 240

        for (x,y,w,h), wt in zip(boxes, weights):
            score = float(wt)
            if score > best:
                best = score
            if score >= self.confidence:
                human = True
                X, Y, W, H = int(x*sx), int(y*sy), int(w*sx), int(h*sy)
                cv2.rectangle(out, (X,Y), (X+W, Y+H), (0,0,255), 2)
                cv2.putText(out, f"HUMAN {score:.2f}", (X, max(20, Y-8)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,0,255), 2)

        return human, out, best
