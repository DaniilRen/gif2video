import cv2
import numpy as np
from os import path, getcwd, makedirs
from typing import List, Sequence


class Convertor:
    video_formats = (
        'XVID',  # AVI  codec
        'MJPG',  # Motion JPEG codec
        'DIVX',  # MPEG-4 codec variant for AVI
        'mp4v',  # MPEG-4 video codec for MP4 files
        'H264',  # H.264 codec if supported
        'X264',  # Another variant of H.264 codec
        'AVC1',  # H.264 codec variant for MP4 files
    )

    fourcc_formats = {
        'XVID': '.avi',
        'MJPG': '.avi', 
        'DIVX': '.avi',
        'mp4v': '.mp4',
        'H264': '.mp4',
        'X264': '.mp4',
        'AVC1': '.mp4'
    }



    def __init__(self, input_filename: str, output_filename: str, _format: str | Sequence[str]='mp4v', fps: int=20) -> None:
        self.input_filename = input_filename
        self.output_filename = output_filename
        self.fps = fps

        self._format = _format
        self.single_format = isinstance(self._format, str)

        self.frame_size = None
        self.frames: List[np.ndarray] = []
        self.cap = cv2.VideoCapture(self.input_filename)
        if not self.cap.isOpened():
            print("Error: Could not open GIF file.")
            return

    def get_gif_frames(self) -> str:
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            self.frames.append(frame)
        
        if self.frames:
            height, width = self.frames[0].shape[:2]
            self.frame_size = (width, height)
        
        self.cap.release()
        return "got gif frames"

    def convert(self) -> str:
        self.get_gif_frames()
        if self.single_format:
            self._format = [self._format]

        for _format in self._format:
            if _format not in self.video_formats:
                print(f"! Error: video format: '{_format}' is not available")
                continue
            fourcc = cv2.VideoWriter_fourcc(*_format)
            full_output_filename = self.output_filename + self.fourcc_formats[_format]
            out = cv2.VideoWriter(full_output_filename, fourcc, self.fps, self.frame_size)

            if not out.isOpened():
                print("! Error: Could not create VideoWriter")
                return "failed to create writer"
                
            for frame in self.frames:
                out.write(frame)
            out.release()
            msg = f"-> converted gif to video: '{_format}', location: {full_output_filename}"
            print(msg)

        return "Done !"


# Example usage
if __name__ == "__main__":
    # change paths if needed
    input_file = path.abspath(path.join(getcwd(), "assets", "test.gif"))

    output_dir = path.abspath(path.join(getcwd(), "assets", "output"))
    makedirs(output_dir, exist_ok=True)
    output_file = path.join(output_dir, "result_video") 

    # Example formats. You can use a single string or a sequence of formats
    formats = ('mp4v', 'XVID')

    # Calling convert() method
    _convertor = Convertor(input_file, output_file, formats)
    _convertor.convert()