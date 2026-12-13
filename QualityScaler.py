
# Standard library imports
import sys
from dataclasses import dataclass, field
from functools  import cache
from time       import sleep, time as time_now
from webbrowser import open as open_browser
from enum       import Enum

from shutil     import rmtree as remove_directory, disk_usage as shutil_disk_usage
from timeit     import default_timer as timer

from typing    import Any, Callable, ClassVar, Optional, List, Dict
from threading import Thread
from queue     import Empty, Full
from itertools import repeat
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import ( 
    Process        as multiprocessing_Process,
    Queue          as multiprocessing_Queue,
    Event          as multiprocessing_Event,
    Pool           as multiprocessing_Pool,
    Manager        as multiprocessing_Manager,
    freeze_support as multiprocessing_freeze_support
)

from json import (
    load  as json_load, 
    dumps as json_dumps
)

from os import (
    sep      as os_separator,
    devnull  as os_devnull,
    getpid   as os_getpid,
    makedirs as os_makedirs,
    listdir  as os_listdir,
    remove   as os_remove,
    fdopen   as os_fdopen,
    open     as os_open,
    O_WRONLY as os_O_WRONLY,
    O_CREAT  as os_O_CREAT
)

from os.path import (
    basename   as os_path_basename,
    dirname    as os_path_dirname,
    abspath    as os_path_abspath,
    join       as os_path_join,
    exists     as os_path_exists,
    splitext   as os_path_splitext,
    expanduser as os_path_expanduser
)

from subprocess import (
    Popen                as subprocess_Popen,
    PIPE                 as subprocess_PIPE,
    DEVNULL              as subprocess_DEVNULL,
    STARTUPINFO          as subprocess_STARTUPINFO,
    STARTF_USESHOWWINDOW as subprocess_STARTF_USESHOWWINDOW,
    TimeoutExpired       as subprocess_TimeoutExpired
)

if sys.platform == "win32":
    from winotify import Notification as winotify_Notification
    from win32api import SetFileAttributes as win32_SetFileAttributes
    from win32con import (
        FILE_ATTRIBUTE_NOT_CONTENT_INDEXED as win32_FILE_ATTRIBUTE_NOT_CONTENT_INDEXED,
        FILE_ATTRIBUTE_SYSTEM              as win32_FILE_ATTRIBUTE_SYSTEM,
        FILE_ATTRIBUTE_HIDDEN              as win32_FILE_ATTRIBUTE_HIDDEN,
    )

# Third-party library imports
from natsort import natsorted
from psutil import (
    Process             as psutil_Process,
    IDLE_PRIORITY_CLASS as psutil_IDLE_PRIORITY_CLASS,
    virtual_memory      as psutil_virtual_memory,
)
from onnxruntime import (
    InferenceSession          as onnxruntime_InferenceSession,
    SessionOptions            as onnxruntime_SessionOptions,
    GraphOptimizationLevel    as onnxruntime_GraphOptimizationLevel,
    get_available_providers   as onnxruntime_get_available_providers,
    get_version_string        as onnxruntime_get_version_string
)

from PIL.Image import (
    open      as pillow_image_open,
    fromarray as pillow_image_fromarray
)

from cv2 import (
    CAP_PROP_FPS,
    CAP_PROP_FRAME_COUNT,
    CAP_PROP_FRAME_HEIGHT,
    CAP_PROP_FRAME_WIDTH,
    COLOR_BGR2RGB,
    COLOR_GRAY2RGB,
    COLOR_BGR2RGBA,
    COLOR_RGB2GRAY,
    IMREAD_UNCHANGED,
    IMWRITE_JPEG_QUALITY,
    IMWRITE_PNG_COMPRESSION,
    INTER_LINEAR,
    INTER_AREA,
    CV_8U,
    VideoCapture as opencv_VideoCapture,
    cvtColor     as opencv_cvtColor,
    imdecode     as opencv_imdecode,
    imencode     as opencv_imencode,
    resize       as opencv_resize,
    GaussianBlur as opencv_GaussianBlur,
    addWeighted  as opencv_addWeighted,
    setNumThreads as opencv_setNumThreads,
)

from numpy import (
    frombuffer        as numpy_frombuffer,
    concatenate       as numpy_concatenate,
    transpose         as numpy_transpose,
    ascontiguousarray as numpy_ascontiguousarray,
    expand_dims       as numpy_expand_dims,
    squeeze     as numpy_squeeze,
    clip        as numpy_clip,
    mean        as numpy_mean,
    repeat      as numpy_repeat,
    array_split as numpy_array_split,
    zeros       as numpy_zeros, 
    ones        as numpy_ones,
    arange      as numpy_arange,
    maximum     as numpy_maximum,
    max         as numpy_max, 
    ndarray     as numpy_ndarray,
    pad         as numpy_pad,
    float32,
    uint8
)

# GUI imports
from tkinter import StringVar
from tkinter import DISABLED
from customtkinter import (
    CTk,
    CTkFrame,
    CTkButton,
    CTkEntry,
    CTkFont,
    CTkImage,
    CTkLabel,
    CTkOptionMenu,
    CTkProgressBar,
    CTkScrollableFrame,
    CTkToplevel,
    CTkCanvas,
    filedialog,
    set_appearance_mode,
    set_default_color_theme,
    set_widget_scaling,
    set_window_scaling
)

if sys.stdout is None: sys.stdout = open(os_devnull, "w", encoding="utf-8", errors="replace")
else:                  sys.stdout.reconfigure(encoding="utf-8", errors="replace")

if sys.stderr is None: sys.stderr = open(os_devnull, "w", encoding="utf-8", errors="replace")
else:                  sys.stderr.reconfigure(encoding="utf-8", errors="replace")

def find_by_relative_path(relative_path: str) -> str:
    base_path = getattr(sys, '_MEIPASS', os_path_dirname(os_path_abspath(__file__)))
    return os_path_join(base_path, relative_path)



app_name   = "QualityScaler"
version    = "2026.4"
githubme   = "https://github.com/Djdefrag/QualityScaler/releases"
telegramme = "https://linktr.ee/j3ngystudio"

app_name_color          = "#F274EE"
background_color        = "#000000"
widget_background_color = "#181818"
text_color              = "#C8C8C8"

# FileWidget card palette (loaded-files list)
CARD_BACKGROUND_COLOR   = "#1A1A1A"
CARD_BORDER_COLOR       = "#2B2B2B"
CARD_TITLE_COLOR        = "#ECECEC"
CARD_VALUE_COLOR        = "#C8C8C8"
CARD_MUTED_COLOR        = "#7E7E7E"
CARD_FAINT_COLOR        = "#6A6A6A"
CARD_ACCENT_COLOR       = "#5AA9FF"

# Resume badge (partially-processed videos)
RESUME_BADGE_COLOR      = "#16261C"
RESUME_ACCENT_COLOR     = "#4ADE80"
RESUME_BAR_DIM_COLOR    = "#1E4A33"

# Status badge tint by processing state
MESSAGE_SUCCESS_COLOR   = "#4ADE80"
MESSAGE_WARNING_COLOR   = "#F0B85A"
MESSAGE_ERROR_COLOR     = "#FF5C5C"

# Shared UI style (option widgets), aligned with the file cards
UI_ACCENT_COLOR  = CARD_ACCENT_COLOR
UI_BORDER_COLOR  = CARD_BORDER_COLOR
UI_CORNER_RADIUS = 6


VRAM_model_usage = {
    'LVAx2':           2,
    'RealESR_Gx4':     2.5,
    'RealESR_Ax4':     2.5,
    'BSRGANx2':        0.8,
    'BSRGANx4':        0.75,
    'RealESRGANx4':    0.75,
    'MSharpx4':        1.5,
    'IRCNN_Mx1':       4,
    'IRCNN_Lx1':       4,
    'NomosWebPhoto_RealPLKSRx4': 1.5,  # Added PLKSR
    'SwinIRLargex4':              0.75, # Added SwinIR (smaller tiles due to high VRAM overhead)
}

MENU_LIST_SEPARATOR = [ "----" ]
LVA_models        = [ "LVAx2"                      ] 
RealESR_models    = [ "RealESR_Gx4", "RealESR_Ax4" ]
BSRGAN_models     = [ "BSRGANx2",    "BSRGANx4"    ]
RealESRGAN_models = [ "RealESRGANx4"               ]
MSharp_models     = [ "MSharpx4"                   ]
IRCNN_models      = [ "IRCNN_Mx1",   "IRCNN_Lx1"   ]
PLKSR_models  = [ "NomosWebPhoto_RealPLKSRx4" ]
SwinIR_models = [ "SwinIRLargex4" ]

# SwinIR's ONNX export hardcodes the 8px attention-window split (H//8, 8, W//8, 8):
# model input H/W must be divisible by 8 or the Reshape nodes crash (DirectML/CPU).
SWINIR_WINDOW_SIZE = 8

AI_models_list = ( 
    LVA_models          + MENU_LIST_SEPARATOR +
    RealESR_models      + MENU_LIST_SEPARATOR + 
    BSRGAN_models       + MENU_LIST_SEPARATOR +
    RealESRGAN_models   + MENU_LIST_SEPARATOR +
    MSharp_models       + MENU_LIST_SEPARATOR +
    IRCNN_models        + MENU_LIST_SEPARATOR +
    PLKSR_models        + MENU_LIST_SEPARATOR +
    SwinIR_models
)

zoom_option_list       = [ "50%", "75%", "100%", "125%", "150%", "175%" ]
AI_multithreading_list = [ "OFF", "2 threads", "4 threads", "6 threads", "8 threads"]
sharpening_list        = [ "OFF", "Low", "High" ]
gpus_list              = [ "No GPU found" ]
keep_frames_list       = [ "OFF", "ON" ]
image_extension_list   = [ ".png", ".jpg", ".bmp", ".tiff" ]
video_extension_list   = [ ".mp4", ".mkv", ".avi", ".mov" ]
video_codec_list = [ 
    "x264",       "x265",       MENU_LIST_SEPARATOR[0],
    "h264_nvenc", "hevc_nvenc", MENU_LIST_SEPARATOR[0],
    "h264_amf",   "hevc_amf",   MENU_LIST_SEPARATOR[0],
    "h264_qsv",   "hevc_qsv",
]

OUTPUT_PATH_CODED    = "Same path as input files"
DOCUMENT_PATH        = os_path_join(os_path_expanduser('~'), 'Documents')
USER_PREFERENCE_PATH = find_by_relative_path(f"{DOCUMENT_PATH}{os_separator}{app_name}_{version}_userpreference.json")
FFMPEG_EXE_PATH      = find_by_relative_path(f"Assets{os_separator}ffmpeg.exe")
LOGO_PNG_PATH        = find_by_relative_path(f"Assets{os_separator}logo.png")

COMPLETED_STATUS = "Completed"
ERROR_STATUS     = "Error"
STOP_STATUS      = "Stop"
CLOSE_APP_STATUS = "CloseApp"

MIN_FREE_DISK_SPACE_GB = 2


@dataclass
class UserPreferences:
    app_zoom:             str = "100%"
    ai_model:             str = AI_models_list[0]
    ai_multithreading:    str = AI_multithreading_list[0]
    gpu:                  str = gpus_list[0]
    keep_frames:          bool = True
    image_extension:      str = image_extension_list[0]
    video_extension:      str = video_extension_list[0]
    video_codec:          str = video_codec_list[0]
    sharpening:           str = sharpening_list[1]
    output_path:          str = OUTPUT_PATH_CODED
    input_resize_factor:  str = "50"
    output_resize_factor: str = "100"
    vram_limiter:         str = "4"


@dataclass
class AppState:
    preferences:                   UserPreferences
    window:                        Optional[CTk] = None
    info_message:                  Optional[StringVar] = None
    selected_output_path:          Optional[StringVar] = None
    selected_input_resize_factor:  Optional[StringVar] = None
    selected_output_resize_factor: Optional[StringVar] = None
    selected_VRAM_limiter:         Optional[StringVar] = None
    selected_video_codec:          Optional[StringVar] = None
    file_widget:                   Optional["FileWidget"] = None
    process_upscale_orchestrator:  Optional[Any] = None
    process_status_q:              Optional[multiprocessing_Queue] = None
    video_frames_and_info_q:       Optional[multiprocessing_Queue] = None
    event_stop_upscale_process:    Optional[Any] = None
    selected_file_list:            list[str] = field(default_factory=list)
    completed_video_files:         set = field(default_factory=set)
    queue_engine:                  Optional[Any] = None


app_state: Optional[AppState] = None


# =====================================================================
# QUEUE ENGINE DATA STRUCTURES & DEFINITIONS
# =====================================================================

class QueueStatus(Enum):
    IN_QUEUE  = "In Queue"
    UPSCALING = "Upscaling"
    COMPLETED = "Completed"
    ERROR     = "Error"
    STOPPED   = "Stopped"

@dataclass
class QueueItem:
    id:                         str
    file_path:                  str
    output_path:                str
    is_video:                   bool
    ai_model:                   str
    sharpening_amount:          float
    ai_multithreading:          int
    input_resize_factor:        float
    output_resize_factor:       float
    gpu:                        str
    tiles_resolution:           int
    image_extension:            str
    video_extension:            str
    video_codec:                str
    keep_frames:                bool
    
    # State tracking
    status:                     QueueStatus = QueueStatus.IN_QUEUE
    error_message:              Optional[str] = None
    
    # Timing
    start_time:                 float = 0.0
    end_time:                   float = 0.0
    elapsed_seconds:            int = 0
    timer_active:               bool = False
    
    # UI references
    card_frame:                 Optional[Any] = None
    status_label:               Optional[Any] = None
    timer_label:                Optional[Any] = None
    path_entry:                 Optional[Any] = None

    def get_formatted_time(self) -> str:
        seconds = self.elapsed_seconds
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"

QUEUE_STATUS_COLORS = {
    QueueStatus.IN_QUEUE:  ("#2B2B2B", "#A0A0A0"),
    QueueStatus.UPSCALING: ("#1B3A4B", "#5AA9FF"),
    QueueStatus.COMPLETED: ("#16261C", "#4ADE80"),
    QueueStatus.ERROR:     ("#3D1C1C", "#FF5C5C"),
    QueueStatus.STOPPED:   ("#3A3018", "#F0B85A"),
}


# Vertical position (rely) of each row in the right-hand options panel
ROW_STEP   = 0.0825
ROW_HEADER = 0.05
_ROW_FIRST = 0.125

def _row(index: int) -> float: return _ROW_FIRST + index * ROW_STEP

ROW_AI_MODEL          = _row(0)
ROW_AI_SHARPENING     = _row(1)
ROW_AI_MULTITHREADING = _row(2)
ROW_RESOLUTION        = _row(3)
ROW_GPU               = _row(4)
ROW_OUTPUT_FORMAT     = _row(5)
ROW_CODEC             = _row(6)
ROW_OUTPUT_PATH       = _row(9)
ROW_ACTIONS           = _row(10)

# Horizontal position (relx) of widgets, by column slot
COL_INFO_L = 0.625
COL_INFO_R = 0.858
COL_TEXT_L = COL_INFO_L + 0.08
COL_TEXT_R = COL_INFO_R + 0.08
COL_MENU_L = COL_TEXT_L - 0.0127
COL_MENU_R = COL_TEXT_R - 0.0127

# Header / zoom / links area
COL_TITLE  = 0.66
COL_ZOOM   = COL_TITLE + 0.2
COL_MENU_C = COL_ZOOM + 0.0355

little_textbox_width = 74
little_menu_width = 98

supported_file_extensions = [
    '.heic', '.jpg', '.jpeg', '.JPG', '.JPEG', '.png',
    '.PNG', '.webp', '.WEBP', '.bmp', '.BMP', '.tif',
    '.tiff', '.TIF', '.TIFF', '.mp4', '.MP4', '.webm',
    '.WEBM', '.mkv', '.MKV', '.flv', '.FLV', '.gif',
    '.GIF', '.m4v', ',M4V', '.avi', '.AVI', '.mov',
    '.MOV', '.qt', '.3gp', '.mpg', '.mpeg', ".vob"
]

supported_video_extensions = [
    '.mp4', '.MP4', '.webm', '.WEBM', '.mkv', '.MKV',
    '.flv', '.FLV', '.gif', '.GIF', '.m4v', ',M4V',
    '.avi', '.AVI', '.mov', '.MOV', '.qt', '.3gp',
    '.mpg', '.mpeg', ".vob"
]

_supported_video_extensions_set = {ext.lower() for ext in supported_video_extensions}


# GPU -------------------

@dataclass
class GPU:
    name:      str
    vram_gb:   float
    device_id: int
    vendor_id: int = 0

    AUTO:   ClassVar[str] = "Auto"
    NO_GPU: ClassVar[str] = "No GPU found"

    VENDOR_NVIDIA: ClassVar[int] = 0x10DE
    VENDOR_AMD:    ClassVar[int] = 0x1002
    VENDOR_INTEL:  ClassVar[int] = 0x8086

    detected: ClassVar[list["GPU"]] = []

    @property
    def vram_limit(self) -> int:
        return max(1, int(self.vram_gb))

    @property
    def hardware_codec(self) -> Optional[str]:
        return {
            self.VENDOR_NVIDIA: "h264_nvenc",
            self.VENDOR_AMD:    "h264_amf",
            self.VENDOR_INTEL:  "h264_qsv",
        }.get(self.vendor_id)

    @classmethod
    def detect(cls) -> None:
        cls.detected = cls._enumerate()

    @classmethod
    def find(cls, name: str) -> Optional["GPU"]:
        return next((gpu for gpu in cls.detected if gpu.name == name), None)

    @classmethod
    def menu_list(cls) -> list[str]:
        return [gpu.name for gpu in cls.detected] if cls.detected else [cls.NO_GPU]

    @classmethod
    def default(cls) -> str:
        return cls.detected[0].name if cls.detected else cls.NO_GPU

    @classmethod
    def device_id_for(cls, selected: str) -> str:
        if not cls.detected:
            return cls.AUTO
        gpu = cls.find(selected)
        return str(gpu.device_id) if gpu is not None else str(cls.detected[0].device_id)

    @classmethod
    def vram_for(cls, selected: str) -> Optional[int]:
        if not cls.detected:
            return None
        gpu = cls.find(selected)
        return gpu.vram_limit if gpu is not None else None

    @classmethod
    def codec_for(cls, selected: str) -> Optional[str]:
        if not cls.detected:
            return None
        gpu = cls.find(selected)
        return gpu.hardware_codec if gpu is not None else None

    @staticmethod
    def _shorten_name(raw_name: str) -> str:
        if not raw_name:
            return raw_name

        cleaned = raw_name
        for marker in ("(R)", "(TM)", "(C)", "\u00ae", "\u2122", "\u00a9"):
            cleaned = cleaned.replace(marker, " ")

        GENERIC_WORDS = {"GRAPHICS", "SERIES", "FAMILY"}

        def _strip_words(text: str, words: set) -> str:
            return " ".join(t for t in text.split() if t.upper() not in words).strip()

        primary = _strip_words(cleaned, {"NVIDIA", "GEFORCE", "AMD", "INTEL", "CORPORATION", "ADVANCED", "MICRO", "DEVICES", "RADEON"})

        if not primary or all(token.upper() in GENERIC_WORDS for token in primary.split()):
            primary = _strip_words(cleaned, {"NVIDIA", "GEFORCE", "AMD", "INTEL", "CORPORATION", "ADVANCED", "MICRO", "DEVICES"})

        return primary if primary else raw_name.strip()

    @staticmethod
    def _enumerate() -> list["GPU"]:
        if sys.platform != "win32":
            return []

        import ctypes

        class _LUID(ctypes.Structure):
            _fields_ = [("LowPart", ctypes.c_uint32), ("HighPart", ctypes.c_int32)]

        class _GUID(ctypes.Structure):
            _fields_ = [
                ("Data1", ctypes.c_uint32),
                ("Data2", ctypes.c_uint16),
                ("Data3", ctypes.c_uint16),
                ("Data4", ctypes.c_ubyte * 8),
            ]

        class _DXGI_ADAPTER_DESC1(ctypes.Structure):
            _fields_ = [
                ("Description",           ctypes.c_wchar * 128),
                ("VendorId",              ctypes.c_uint),
                ("DeviceId",              ctypes.c_uint),
                ("SubSysId",              ctypes.c_uint),
                ("Revision",              ctypes.c_uint),
                ("DedicatedVideoMemory",  ctypes.c_size_t),
                ("DedicatedSystemMemory", ctypes.c_size_t),
                ("SharedSystemMemory",    ctypes.c_size_t),
                ("AdapterLuid",           _LUID),
                ("Flags",                 ctypes.c_uint),
            ]

        DXGI_ADAPTER_FLAG_SOFTWARE = 2
        IID_IDXGIFactory1 = _GUID(
            0x770aae78, 0xf26f, 0x4dba,
            (ctypes.c_ubyte * 8)(0xa8, 0x29, 0x25, 0x3c, 0x83, 0xd1, 0xb3, 0x87)
        )

        def _com_method(obj_ptr, index, restype, argtypes):
            vtable    = ctypes.cast(obj_ptr, ctypes.POINTER(ctypes.c_void_p))[0]
            func_addr = ctypes.cast(vtable, ctypes.POINTER(ctypes.c_void_p))[index]
            return ctypes.WINFUNCTYPE(restype, *argtypes)(func_addr)

        gpus:       list["GPU"]    = []
        seen_names: dict[str, int] = {}

        try:
            factory = ctypes.c_void_p()
            hr = ctypes.windll.dxgi.CreateDXGIFactory1(ctypes.byref(IID_IDXGIFactory1), ctypes.byref(factory))
            if hr != 0 or not factory.value:
                return []

            EnumAdapters1  = _com_method(factory, 12, ctypes.c_int32, [ctypes.c_void_p, ctypes.c_uint, ctypes.POINTER(ctypes.c_void_p)])
            FactoryRelease = _com_method(factory, 2,  ctypes.c_ulong, [ctypes.c_void_p])

            try:
                adapter_index  = 0
                hardware_index = 0
                while True:
                    adapter = ctypes.c_void_p()
                    if EnumAdapters1(factory, adapter_index, ctypes.byref(adapter)) != 0:
                        break

                    desc           = _DXGI_ADAPTER_DESC1()
                    GetDesc1       = _com_method(adapter, 10, ctypes.c_int32, [ctypes.c_void_p, ctypes.POINTER(_DXGI_ADAPTER_DESC1)])
                    AdapterRelease = _com_method(adapter, 2,  ctypes.c_ulong, [ctypes.c_void_p])
                    GetDesc1(adapter, ctypes.byref(desc))

                    if not (desc.Flags & DXGI_ADAPTER_FLAG_SOFTWARE):
                        vram_gb      = round(desc.DedicatedVideoMemory / (1024 ** 3), 1)
                        display_name = GPU._shorten_name(desc.Description)

                        if display_name in seen_names:
                            seen_names[display_name] += 1
                            display_name = f"{display_name} ({seen_names[display_name]})"
                        else:
                            seen_names[display_name] = 1

                        gpus.append(GPU(name=display_name, vram_gb=vram_gb, device_id=hardware_index, vendor_id=desc.VendorId))
                        hardware_index += 1

                    AdapterRelease(adapter)
                    adapter_index += 1
            finally:
                FactoryRelease(factory)

        except Exception as exception:
            print(f"[{app_name}] GPU detection failed: {exception}")
            return []

        return gpus


# AI engine -------------------

def get_available_AI_providers() -> list[str]:
    try:
        return list(onnxruntime_get_available_providers())
    except Exception:
        return []

def is_directml_available() -> bool:
    return any("Dml" in provider or "DirectML" in provider for provider in get_available_AI_providers())

def get_AI_providers() -> list[str]:
    return ["DmlExecutionProvider"] if is_directml_available() else ["CPUExecutionProvider"]

def get_AI_engine_info() -> str:
    try:
        AI_engine_version = onnxruntime_get_version_string()
        AI_provider_name  = "DirectML" if is_directml_available() else "CPU"
        return f"AI engine {AI_engine_version} + {AI_provider_name}"
    except Exception:
        return ""


# AI -------------------

def get_model_upscale_factor(selected_AI_model: str) -> int:
    if   "x1" in selected_AI_model: return 1
    elif "x2" in selected_AI_model: return 2
    elif "x3" in selected_AI_model: return 3
    elif "x4" in selected_AI_model: return 4
    else:                           return 1

class AI_upscale:

    def __init__(
            self, 
            selected_AI_model:   str, 
            selected_gpu:        str, 
            input_resize_factor: float,
            tiles_resolution:    int,
        ):
        
        self.selected_AI_model   = selected_AI_model
        self.selected_gpu        = selected_gpu
        self.input_resize_factor = input_resize_factor
        self.tiles_resolution    = tiles_resolution
        
        # ONNX file path resolver
        def resolve_model_path(model_name: str) -> str:
            base_folder = f"AI-onnx{os_separator}"
            candidates = [
                f"{base_folder}{model_name}_fp16.onnx",
                f"{base_folder}{model_name}_fp32.onnx",
                f"{base_folder}{model_name}.onnx"
            ]
            for path in candidates:
                full_path = find_by_relative_path(path)
                if os_path_exists(full_path):
                    return full_path
            # Fallback to default naming convention if not found yet
            return find_by_relative_path(f"{base_folder}{model_name}_fp16.onnx")

        self.selected_AI_model_path = resolve_model_path(self.selected_AI_model)
        self.upscale_factor         = get_model_upscale_factor(self.selected_AI_model)

        self.inferenceSession = None
        self.input_name       = None
        self.onnx_input       = None

    def _load_inferenceSession(self) -> onnxruntime_InferenceSession:
        providers = get_AI_providers()
        provider_options = []
        for provider in providers:
            if provider == "DmlExecutionProvider":
                if self.selected_gpu == "Auto":
                    provider_options.append({"performance_preference": "high_performance"})
                else:
                    provider_options.append({"device_id": str(self.selected_gpu)})
            else:
                provider_options.append({})

        sess_options                          = onnxruntime_SessionOptions()
        sess_options.enable_profiling         = False
        sess_options.intra_op_num_threads     = 1
        sess_options.graph_optimization_level = onnxruntime_GraphOptimizationLevel.ORT_ENABLE_ALL

        inference_session = onnxruntime_InferenceSession(
            path_or_bytes    = self.selected_AI_model_path, 
            sess_options     = sess_options,
            providers        = providers,
            provider_options = provider_options,
        )

        return inference_session

    def calculate_target_resolution(self, image: numpy_ndarray) -> tuple:
        height, width = get_image_resolution(image)
        return height * self.upscale_factor, width * self.upscale_factor

    def resize_with_input_factor(self, image: numpy_ndarray) -> numpy_ndarray:
        return resize_with_factor(image, self.input_resize_factor, INTER_AREA)

    def image_need_tilling(self, image: numpy_ndarray) -> bool:
        height, width = get_image_resolution(image)
        return (height * width) > (self.tiles_resolution * self.tiles_resolution)

    def calculate_tiles_number(self, image: numpy_ndarray) -> tuple:
        height, width = get_image_resolution(image)
        tiles_x = (width  + self.tiles_resolution - 1) // self.tiles_resolution
        tiles_y = (height + self.tiles_resolution - 1) // self.tiles_resolution
        return tiles_x, tiles_y

    def normalize_image(self, image: numpy_ndarray, original_dtype) -> tuple:
        if original_dtype == uint8:
            max_range = 255.0
        else:
            max_val   = numpy_max(image)
            max_range = 65535.0 if max_val > 256 else 255.0
        image /= max_range
        return image, max_range
    
    def preprocess_image(self, image: numpy_ndarray) -> numpy_ndarray:
        image = numpy_ascontiguousarray(numpy_transpose(image, (2, 0, 1)))
        return numpy_expand_dims(image, axis=0)

    def onnxruntime_inference(self, image: numpy_ndarray) -> numpy_ndarray:
        self.onnx_input[self.input_name] = image
        return self.inferenceSession.run(None, self.onnx_input)[0]

    def postprocess_output(self, onnx_output: numpy_ndarray) -> numpy_ndarray:
        onnx_output = numpy_squeeze(onnx_output, axis=0)
        onnx_output = numpy_clip(onnx_output, 0, 1)
        return numpy_transpose(onnx_output, (1, 2, 0))

    def de_normalize_image(self, onnx_output: numpy_ndarray, max_range: int) -> numpy_ndarray:    
        onnx_output *= max_range
        return onnx_output.astype(uint8) if max_range == 255 else onnx_output.astype(float32)

    def AI_upscale(self, image: numpy_ndarray) -> numpy_ndarray:
        original_dtype = image.dtype
        image          = image.astype(float32, copy=False)
        image_mode     = get_image_mode(image)
        image, norm_range = self.normalize_image(image, original_dtype)
        image, pad_h, pad_w = self._pad_for_window_alignment(image)

        match image_mode:
            case "RGB":
                image = self.preprocess_image(image)
                onnx_output  = self.onnxruntime_inference(image)
                onnx_output  = self.postprocess_output(onnx_output)
                output_image = self.de_normalize_image(onnx_output, norm_range)

                return self._crop_window_alignment(output_image, pad_h, pad_w)
            
            case "RGBA":
                alpha = image[:, :, 3]
                image = image[:, :, :3]
                image = opencv_cvtColor(image, COLOR_BGR2RGB)

                image = image.astype(float32)
                alpha = alpha.astype(float32)

                image = self.preprocess_image(image)
                onnx_output_image = self.onnxruntime_inference(image)
                onnx_output_image = self.postprocess_output(onnx_output_image)
                onnx_output_image = opencv_cvtColor(onnx_output_image, COLOR_BGR2RGBA)

                alpha = numpy_expand_dims(alpha, axis=-1)
                alpha = numpy_repeat(alpha, 3, axis=-1)
                alpha = self.preprocess_image(alpha)
                onnx_output_alpha = self.onnxruntime_inference(alpha)
                onnx_output_alpha = self.postprocess_output(onnx_output_alpha)
                onnx_output_alpha = opencv_cvtColor(onnx_output_alpha, COLOR_RGB2GRAY)

                onnx_output_image[:, :, 3] = onnx_output_alpha
                output_image = self.de_normalize_image(onnx_output_image, norm_range)

                return self._crop_window_alignment(output_image, pad_h, pad_w)
            
            case "Grayscale":
                image = opencv_cvtColor(image, COLOR_GRAY2RGB)
                image = self.preprocess_image(image)
                onnx_output  = self.onnxruntime_inference(image)
                onnx_output  = self.postprocess_output(onnx_output)
                output_image = opencv_cvtColor(onnx_output, COLOR_RGB2GRAY)
                output_image = self.de_normalize_image(output_image, norm_range)

                return self._crop_window_alignment(output_image, pad_h, pad_w)

            case _:
                return self._crop_window_alignment(image, pad_h, pad_w)

    def _tile_feather_weights(self, length: int, ramp: int) -> numpy_ndarray:
        weights = numpy_ones(length, dtype = float32)
        r       = min(ramp, length // 2)
        if r > 0:
            edge               = numpy_arange(1, r + 1, dtype = float32) / (r + 1)
            weights[:r]        = edge
            weights[length-r:] = edge[::-1]
        return weights

    def _pad_for_window_alignment(self, image: numpy_ndarray) -> tuple:
        # SwinIR requires H/W divisible by its attention window size: pad bottom/right
        # (replicate) so any input size is accepted, the extra pixels are cropped later.
        # 'edge' instead of 'reflect' because reflect fails when pad >= dimension.
        if self.selected_AI_model not in SwinIR_models:
            return image, 0, 0

        img_height, img_width = get_image_resolution(image)
        window                = SWINIR_WINDOW_SIZE
        pad_h                 = (window - img_height % window) % window
        pad_w                 = (window - img_width  % window) % window

        if pad_h == 0 and pad_w == 0:
            return image, 0, 0

        pad_cfg = ((0, pad_h), (0, pad_w), (0, 0)) if image.ndim == 3 else ((0, pad_h), (0, pad_w))
        return numpy_pad(image, pad_cfg, mode = 'edge'), pad_h, pad_w

    def _crop_window_alignment(self, image: numpy_ndarray, pad_h: int, pad_w: int) -> numpy_ndarray:
        # Remove the upscaled pixels produced by the window-alignment padding
        if pad_h == 0 and pad_w == 0:
            return image
        return image[:image.shape[0] - pad_h * self.upscale_factor, :image.shape[1] - pad_w * self.upscale_factor]

    def AI_upscale_with_tilling(self, image: numpy_ndarray) -> numpy_ndarray:
        OVERLAP = 16

        tiles_x, tiles_y      = self.calculate_tiles_number(image)
        img_height, img_width = get_image_resolution(image)
        t_height, t_width     = self.calculate_target_resolution(image)
        uf                    = self.upscale_factor
        ramp                  = OVERLAP * uf

        tile_w = img_width  // tiles_x
        tile_h = img_height // tiles_y

        pad_cfg = ((OVERLAP, OVERLAP), (OVERLAP, OVERLAP), (0, 0)) if len(image.shape) == 3 else ((OVERLAP, OVERLAP), (OVERLAP, OVERLAP))
        padded  = numpy_pad(image, pad_cfg, mode = 'reflect')

        image_mode = get_image_mode(image)
        channels   = 1 if image_mode == "Grayscale" else (4 if image_mode == "RGBA" else 3)

        accumulator = numpy_zeros((t_height + 2*ramp, t_width + 2*ramp, channels), dtype = float32)
        weights     = numpy_zeros((t_height + 2*ramp, t_width + 2*ramp, 1),        dtype = float32)

        for ty in range(tiles_y):
            for tx in range(tiles_x):
                cx0 = tx * tile_w
                cy0 = ty * tile_h
                cx1 = img_width  if tx == tiles_x - 1 else (tx + 1) * tile_w
                cy1 = img_height if ty == tiles_y - 1 else (ty + 1) * tile_h

                tile          = padded[cy0 : cy1 + 2*OVERLAP, cx0 : cx1 + 2*OVERLAP]
                upscaled_tile = self.AI_upscale(tile)
                if upscaled_tile.ndim == 2:
                    upscaled_tile = upscaled_tile[:, :, None]

                th, tw = upscaled_tile.shape[0], upscaled_tile.shape[1]

                wy   = self._tile_feather_weights(th, ramp)
                wx   = self._tile_feather_weights(tw, ramp)
                mask = (wy[:, None] * wx[None, :])[:, :, None]

                y0 = cy0 * uf
                x0 = cx0 * uf

                accumulator[y0 : y0 + th, x0 : x0 + tw] += upscaled_tile.astype(float32) * mask
                weights[y0 : y0 + th, x0 : x0 + tw]     += mask

        accumulator = accumulator[ramp : ramp + t_height, ramp : ramp + t_width]
        weights     = weights[ramp : ramp + t_height, ramp : ramp + t_width]
        numpy_maximum(weights, 1e-6, out = weights)
        blended = accumulator / weights + 0.5

        if image_mode == "Grayscale":
            return blended[:, :, 0].astype(uint8)
        return blended.astype(uint8)

    def AI_orchestration(self, image: numpy_ndarray) -> numpy_ndarray:
        if self.inferenceSession is None:
            self.inferenceSession = self._load_inferenceSession()
            self.input_name       = self.inferenceSession.get_inputs()[0].name
            self.onnx_input       = { self.input_name: None }
            
        resized_image = self.resize_with_input_factor(image)

        if self.image_need_tilling(resized_image):
            return self.AI_upscale_with_tilling(resized_image)
        else:
            return self.AI_upscale(resized_image)


# Upscale task -------------------

def _build_name_suffix(
        selected_AI_model:          str,
        input_resize_factor:        float,
        output_resize_factor:       float,
        selected_sharpening_amount: float
        ) -> str:

    suffix  = f"_{selected_AI_model}"
    suffix += f"_InputR-{str(int(input_resize_factor * 100))}"
    suffix += f"_OutputR-{str(int(output_resize_factor * 100))}"

    match selected_sharpening_amount:
        case 0.3: suffix += "_Sharpening-Low"
        case 0.5: suffix += "_Sharpening-High"

    return suffix

def _build_output_path_base(source_path: str, selected_output_path: str) -> str:
    if selected_output_path == OUTPUT_PATH_CODED or not selected_output_path:
        base, _ = os_path_splitext(source_path)
        return base
    clean_out = os_path_abspath(selected_output_path).rstrip("/\\")
    base, _   = os_path_splitext(os_path_basename(source_path))
    return f"{clean_out}{os_separator}{base}"

class VideoUpscaleTask:

    def __init__(
            self, 
            video_path:                 str,
            selected_output_path:       str,
            selected_AI_model:          str,
            selected_AI_multithreading: int, 
            selected_gpu:               str,
            tiles_resolution:           int,
            input_resize_factor:        float,
            output_resize_factor:       float,
            selected_sharpening_amount: float,
            selected_video_extension:   str,
            selected_video_codec:       str,
            ) -> None:
        
        self.video_path                 = video_path
        self.selected_output_path       = selected_output_path
        self.selected_AI_model          = selected_AI_model
        self.selected_AI_multithreading = selected_AI_multithreading
        self.selected_gpu               = selected_gpu
        self.tiles_resolution           = tiles_resolution
        self.input_resize_factor        = input_resize_factor
        self.output_resize_factor       = output_resize_factor
        self.selected_sharpening_amount = selected_sharpening_amount
        self.selected_video_codec       = selected_video_codec
        self.selected_video_extension   = selected_video_extension

        self.upscale_factor = get_model_upscale_factor(selected_AI_model)
        
        self.target_directory = self._prepare_output_video_directory_name(
            video_path                 = self.video_path,
            selected_output_path       = self.selected_output_path, 
            selected_AI_model          = self.selected_AI_model,
            input_resize_factor        = self.input_resize_factor, 
            output_resize_factor       = self.output_resize_factor, 
            selected_sharpening_amount = self.selected_sharpening_amount
        )

        self.video_output_path = self._prepare_output_video_filename(
            video_path                 = self.video_path, 
            selected_output_path       = self.selected_output_path, 
            selected_AI_model          = self.selected_AI_model, 
            input_resize_factor        = self.input_resize_factor, 
            output_resize_factor       = self.output_resize_factor, 
            selected_video_extension   = self.selected_video_extension, 
            selected_sharpening_amount = self.selected_sharpening_amount
        )

        self.video_fps            = get_video_fps(self.video_path)
        self.effective_codec      = {"x264": "libx264", "x265": "libx265"}.get(self.selected_video_codec, self.selected_video_codec)
        self.ffmpeg_txt_file_path = f"{os_path_splitext(self.video_output_path)[0]}.txt"

        self.extracted_frames_paths  = None
        self.extracted_frames_number = None
        self.upscaled_frame_paths    = None
        self.original_width          = None
        self.original_height         = None
        self.AI_input_height         = None
        self.AI_input_width          = None
        self.target_height           = None
        self.target_width            = None
        self.optimal_threads_number  = None
        self.frames_paths_to_upscale = None
        self.frames_chunks_list      = None
        self.upscaled_frames_counter = None

    def _complete_init(self, extracted_frames_paths: list[str]):
        self.extracted_frames_paths = extracted_frames_paths
        self.extracted_frames_number = len(self.extracted_frames_paths)

        self.original_height, self.original_width = self._get_video_resolution(image_read(self.extracted_frames_paths[0]))

        self.AI_input_height, self.AI_input_width = self._calculate_input_resolution(
            original_height     = self.original_height,
            original_width      = self.original_width,
            input_resize_factor = self.input_resize_factor
        )
        self.target_height, self.target_width = self._calculate_output_resolution(
            AI_input_height      = self.AI_input_height,
            AI_input_width       = self.AI_input_width,
            upscale_factor       = self.upscale_factor,
            output_resize_factor = self.output_resize_factor
        )

        self.upscaled_frame_paths = self._prepare_upscaled_frame_path_list(
            extracted_frames_paths     = self.extracted_frames_paths,
            selected_AI_model          = self.selected_AI_model,
            input_resize_factor        = self.input_resize_factor,
            output_resize_factor       = self.output_resize_factor,
            selected_sharpening_amount = self.selected_sharpening_amount
        )

        self.optimal_threads_number = self._calculate_optimal_threads_number(
            tiles_resolution           = self.tiles_resolution,
            selected_AI_multithreading = self.selected_AI_multithreading
        )

        self.frames_paths_to_upscale = [
            (i, o) for i, o in zip(self.extracted_frames_paths, self.upscaled_frame_paths) 
            if not os_path_exists(o)
        ]
        
        self.frames_chunks_list = [
            list(c) for c in numpy_array_split(self.frames_paths_to_upscale, self.optimal_threads_number)
        ]

        self.upscaled_frames_counter = self.extracted_frames_number - len(self.frames_paths_to_upscale)
        self._log_task_infos()

    def _log_task_infos(self) -> None:        
        info_message = (
            f"[VideoUpscaleTask Created]\n"
            f"  > Input:  {self.video_path}\n"
            f"  > Output: {self.video_output_path}\n"
            f"  AI INFO:\n"
            f"      - AI Model:     {self.selected_AI_model}\n"
            f"      - Sharpening:   {self.selected_sharpening_amount}\n"
            f"      - GPU:          {self.selected_gpu}\n"
            f"      - Threads:      x{self.optimal_threads_number}\n"
            f"  RESOLUTIONS INFO:\n"
            f"      - Video Input:  {self.original_width}x{self.original_height}\n"
            f"      - AI Input:     {self.AI_input_width}x{self.AI_input_height}\n"
            f"      - AI Scale:     x{self.upscale_factor}\n"
            f"      - Out Factor:   x{self.output_resize_factor}\n"
            f"      - Final Output: {self.target_width}x{self.target_height}\n"
            f"  FRAMES INFO:\n"
            f"      - Total frames: {self.extracted_frames_number}\n"
            f"      - To upscale:   {len(self.frames_paths_to_upscale)}\n"
            f"      - Already done: {self.upscaled_frames_counter}"
        )
        print(info_message)

    def _prepare_output_video_filename(
            self,
            video_path:                 str, 
            selected_output_path:       str,
            selected_AI_model:          str, 
            input_resize_factor:        float, 
            output_resize_factor:       float,
            selected_video_extension:   str,
            selected_sharpening_amount: float
            ) -> str:

        output_path  = self._prepare_output_video_directory_name(
            video_path                 = video_path,
            selected_output_path       = selected_output_path,
            selected_AI_model          = selected_AI_model,
            input_resize_factor        = input_resize_factor,
            output_resize_factor       = output_resize_factor,
            selected_sharpening_amount = selected_sharpening_amount,
        )
        return output_path + selected_video_extension

    def _prepare_output_video_directory_name(
            self,
            video_path:                 str, 
            selected_output_path:       str,
            selected_AI_model:          str, 
            input_resize_factor:        float, 
            output_resize_factor:       float,
            selected_sharpening_amount: float
            ) -> str:
        
        output_path  = _build_output_path_base(video_path, selected_output_path)
        output_path += _build_name_suffix(selected_AI_model, input_resize_factor, output_resize_factor, selected_sharpening_amount)
        return output_path

    def _prepare_output_video_frame_filename(
            self,
            frame_path:                 str, 
            selected_AI_model:          str, 
            input_resize_factor:        float, 
            output_resize_factor:       float,
            selected_sharpening_amount: float
            ) -> str:
                
        file_path_no_extension, _ = os_path_splitext(frame_path)
        output_path  = file_path_no_extension
        output_path += _build_name_suffix(selected_AI_model, input_resize_factor, output_resize_factor, selected_sharpening_amount)
        output_path += ".jpg"
        return output_path

    def _prepare_upscaled_frame_path_list(
            self,
            extracted_frames_paths:     list[str],
            selected_AI_model:          str,
            input_resize_factor:        int,
            output_resize_factor:       str,
            selected_sharpening_amount: float
            ) -> list[str]:

        return [
            self._prepare_output_video_frame_filename(
                frame_path,
                selected_AI_model,
                input_resize_factor,
                output_resize_factor,
                selected_sharpening_amount
            )
            for frame_path in extracted_frames_paths
        ]

    def _get_video_resolution(self, frame: numpy_ndarray) -> tuple[int, int]:
        return frame.shape[0], frame.shape[1]

    def _calculate_input_resolution(self, original_height: int, original_width: int, input_resize_factor: float) -> tuple[int, int]:
        aspect_ratio    = original_width / original_height
        AI_input_width  = round((original_width * input_resize_factor) / 2) * 2
        AI_input_height = round((AI_input_width / aspect_ratio) / 2) * 2
        return AI_input_height, AI_input_width
    
    def _calculate_output_resolution(
            self, 
            AI_input_height:      int,
            AI_input_width:       int,
            upscale_factor:       int,
            output_resize_factor: float
        ) -> tuple[int, int]:

        aspect_ratio  = AI_input_width / AI_input_height
        target_width  = round((AI_input_width * upscale_factor * output_resize_factor) / 2) * 2
        target_height = round((target_width / aspect_ratio) / 2) * 2
        return target_height, target_width

    def _calculate_optimal_threads_number(self, tiles_resolution: int, selected_AI_multithreading: int) -> int:
        AI_input_pixels_number              = self.AI_input_height * self.AI_input_width
        max_supported_pixels                = tiles_resolution * tiles_resolution
        max_supported_frames_simultaneously = int(max_supported_pixels // AI_input_pixels_number) 
        optimal_threads_number              = min(max_supported_frames_simultaneously, selected_AI_multithreading)
        return max(1, optimal_threads_number)


# File / Media Utils -------------------

def image_read(file_path: str) -> numpy_ndarray: 
    with open(file_path, 'rb') as file:
        return opencv_imdecode(numpy_frombuffer(file.read(), uint8), IMREAD_UNCHANGED)
    
def image_write(
        file_path: str, 
        file_data: numpy_ndarray, 
        file_extension: str = ".jpg",
        jpeg_quality: int = 95,
        png_compression: int = 1,
        ) -> None: 
    
    encode_params = []
    ext_lower = file_extension.lower()
    if ext_lower in (".jpg", ".jpeg"):
        encode_params = [IMWRITE_JPEG_QUALITY, jpeg_quality]
    elif ext_lower == ".png":
        encode_params = [IMWRITE_PNG_COMPRESSION, png_compression]

    opencv_imencode(file_extension, file_data, encode_params)[1].tofile(file_path)

def delete_file(file_path: str) -> None:
    if os_path_exists(file_path): os_remove(file_path)

def check_if_file_is_video(file: str) -> bool:
    return os_path_splitext(file)[1].lower() in _supported_video_extensions_set

def prepare_output_image_filename(
        image_path:                 str, 
        selected_output_path:       str,
        selected_AI_model:          str, 
        input_resize_factor:        float, 
        output_resize_factor:       float,
        selected_image_extension:   str,
        selected_sharpening_amount: float
        ) -> str:
        
    output_path  = _build_output_path_base(image_path, selected_output_path)
    output_path += _build_name_suffix(selected_AI_model, input_resize_factor, output_resize_factor, selected_sharpening_amount)
    return output_path + selected_image_extension

def get_subprocess_startupinfo() -> Optional[subprocess_STARTUPINFO]:
    if sys.platform != "win32":
        return None
    startupinfo = subprocess_STARTUPINFO()
    startupinfo.dwFlags |= subprocess_STARTF_USESHOWWINDOW
    return startupinfo

def count_ffmpeg_frames(stdout, counter: list) -> None:
    for raw_line in stdout:
        line = raw_line.decode("utf-8", errors = "replace").strip()
        if line.startswith("frame="):
            try: counter[0] = int(line.split("=", 1)[1])
            except ValueError: pass

def run_ffmpeg_with_progress(
        command:          list[str],
        frame_counter:    list[int],
        total_frames:     int,
        status_prefix:    str,
        process_status_q: multiprocessing_Queue,
        event_stop:       multiprocessing_Event,
        startupinfo:      Optional[subprocess_STARTUPINFO],
        idle_priority:    bool = False,
        ) -> Optional[subprocess_Popen]:

    ffmpeg_process = subprocess_Popen(
        command,
        stdin       = subprocess_DEVNULL,
        stdout      = subprocess_PIPE,
        stderr      = subprocess_DEVNULL,
        startupinfo = startupinfo
    )

    if idle_priority:
        try: psutil_Process(ffmpeg_process.pid).nice(psutil_IDLE_PRIORITY_CLASS)
        except Exception: pass

    progress_thread = Thread(target = count_ffmpeg_frames, args = (ffmpeg_process.stdout, frame_counter), daemon = True)
    progress_thread.start()

    while ffmpeg_process.poll() is None:
        if event_stop.is_set():
            print("[FFMPEG] Terminating early due to stop event")
            ffmpeg_process.terminate()
            try:
                ffmpeg_process.wait(timeout=10)
            except subprocess_TimeoutExpired:
                print("[FFMPEG] Did not terminate in time, killing it")
                ffmpeg_process.kill()
                ffmpeg_process.wait(timeout=5)
            progress_thread.join(timeout=5)
            return None
        percent = int((frame_counter[0] / total_frames) * 100) if total_frames > 0 else 0
        write_process_status(process_status_q, f"{status_prefix} {percent}%")
        sleep(1)

    progress_thread.join(timeout=5)
    return ffmpeg_process

def sanitize_fps(frame_rate: float) -> float:
    return frame_rate if frame_rate and frame_rate > 0 else 30.0

def get_video_fps(video_path: str) -> float:
    video_capture = opencv_VideoCapture(video_path)
    frame_rate    = sanitize_fps(video_capture.get(CAP_PROP_FPS))
    video_capture.release()
    return frame_rate

def get_image_resolution(image: numpy_ndarray) -> tuple:
    return image.shape[0], image.shape[1] 

def get_image_mode(image: numpy_ndarray) -> str:
    shape = image.shape
    if len(shape) == 2:                      return "Grayscale"
    elif len(shape) == 3 and shape[2] == 3:  return "RGB"
    elif len(shape) == 3 and shape[2] == 4:  return "RGBA"

def resize_with_factor(image: numpy_ndarray, factor: float, interpolation: int) -> numpy_ndarray:
    height, width = get_image_resolution(image)
    new_width  = int(width  * factor)
    new_height = int(height * factor)
    if new_width  % 2 != 0: new_width  += 1
    if new_height % 2 != 0: new_height += 1
    return opencv_resize(image, (new_width, new_height), interpolation = interpolation)

def resize_with_output_factor(image: numpy_ndarray, output_resize_factor: float) -> numpy_ndarray:
    return resize_with_factor(image, output_resize_factor, INTER_LINEAR)

def sharpen_and_save(
        target_path:    str,
        upscaled_image: numpy_ndarray,
        amount:         float,
        file_extension: str = ".jpg"
        ) -> None:
    try:
        blurred = opencv_GaussianBlur(upscaled_image, (0, 0), sigmaX = 1.2)
        result  = opencv_addWeighted(upscaled_image, 1 + amount, blurred, -amount, 0, dtype = CV_8U)
        image_write(target_path, result, file_extension)
    except Exception as exception:
        print(f"[{app_name}] AI sharpening failed, saving unsharpened upscaled image: {exception}")
        image_write(target_path, upscaled_image, file_extension)


# Upscale pipeline --------------------

def prevent_sleep() -> None:
    if sys.platform != "win32": return
    import ctypes
    try:
        ES_CONTINUOUS      = 0x80000000
        ES_SYSTEM_REQUIRED = 0x00000001
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED)
    except Exception as e:
        print(f"[{app_name}] Warning: could not prevent system sleep: {e}")

def allow_sleep() -> None:
    if sys.platform != "win32": return
    import ctypes
    try:
        ES_CONTINUOUS = 0x80000000
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
    except Exception as e:
        print(f"[{app_name}] Warning: could not restore system sleep state: {e}")

def show_completion_notification() -> None:
    if sys.platform != "win32": return
    try:
        winotify_Notification(
            app_id = app_name,
            title  = app_name,
            msg    = "All files completed! :)",
            icon   = LOGO_PNG_PATH,
        ).show()
    except Exception as e:
        print(f"[{app_name}] Warning: could not show system notification: {e}")

def write_process_status(process_status_q: multiprocessing_Queue, step: str) -> None:
    while not process_status_q.empty(): process_status_q.get()
    process_status_q.put(f"{step}")

def stop_upscale_process() -> None:
    print(f"[{app_name}] stop_upscale_process - setting upscale process stop event")
    if app_state and app_state.event_stop_upscale_process:
        app_state.event_stop_upscale_process.set()

    sleep(0.5)

    if app_state and app_state.process_upscale_orchestrator is not None:
        print(f"[{app_name}] stop_upscale_process - waiting for upscale orchestrator to terminate")
        app_state.process_upscale_orchestrator.kill()
        app_state.process_upscale_orchestrator = None
        print(f"[{app_name}] stop_upscale_process - upscale orchestrator terminated")

    if app_state and app_state.video_frames_and_info_q:
        try:
            while not app_state.video_frames_and_info_q.empty(): app_state.video_frames_and_info_q.get_nowait()
        except Exception as e:
            print(f"[{app_name}] Warning clearing video_frames_and_info_q: {e}")

    if app_state and app_state.process_status_q:
        write_process_status(app_state.process_status_q, STOP_STATUS)
    if app_state and app_state.event_stop_upscale_process:
        app_state.event_stop_upscale_process.clear()

def stop_button_command() -> None:
    if app_state and app_state.queue_engine:
        app_state.queue_engine.stop()
    else:
        stop_upscale_process()

def upscale_button_command() -> None: 
    if app_state and app_state.queue_engine:
        app_state.queue_engine.start()


# ASYNC QUEUE ENGINE ------------------

def update_queue_card_status(item: QueueItem) -> None:
    if item.status_label and item.status_label.winfo_exists():
        bg_col, text_col = QUEUE_STATUS_COLORS.get(item.status, ("#2B2B2B", "#FFFFFF"))
        item.status_label.configure(
            text = item.status.value,
            fg_color = bg_col,
            text_color = text_col
        )
    
    if item.card_frame and item.card_frame.winfo_exists():
        if item.status == QueueStatus.UPSCALING:
            item.card_frame.configure(border_color = CARD_ACCENT_COLOR)
        elif item.status == QueueStatus.COMPLETED:
            item.card_frame.configure(border_color = MESSAGE_SUCCESS_COLOR)
        elif item.status == QueueStatus.ERROR:
            item.card_frame.configure(border_color = MESSAGE_ERROR_COLOR)
        elif item.status == QueueStatus.STOPPED:
            item.card_frame.configure(border_color = MESSAGE_WARNING_COLOR)
        else:
            item.card_frame.configure(border_color = CARD_BORDER_COLOR)

def tick_item_timer(item: QueueItem, root_widget: CTk) -> None:
    if item.timer_active and item.status == QueueStatus.UPSCALING:
        item.elapsed_seconds = int(time_now() - item.start_time)
        if item.timer_label and item.timer_label.winfo_exists():
            item.timer_label.configure(text = f"⏱ {item.get_formatted_time()}")
        root_widget.after(1000, lambda: tick_item_timer(item, root_widget))
    elif not item.timer_active and item.timer_label and item.timer_label.winfo_exists():
        item.timer_label.configure(text = f"⏱ {item.get_formatted_time()}")

class AsyncQueueEngine:
    def __init__(self, root_window: CTk, status_var: StringVar):
        self.root           = root_window
        self.status_var     = status_var
        self.queue: List[QueueItem] = []
        self.current_item:  Optional[QueueItem] = None
        self.is_running     = False
        self.stop_requested = False

    def add_item(self, item: QueueItem) -> None:
        self.queue.append(item)
        update_queue_card_status(item)

    def remove_item(self, item: QueueItem) -> None:
        if item == self.current_item and self.is_running:
            return
        if item in self.queue:
            self.queue.remove(item)
            if item.card_frame and item.card_frame.winfo_exists():
                item.card_frame.destroy()

    def clear(self) -> None:
        if self.is_running:
            return
        self.queue.clear()
        self.current_item = None

    def start(self) -> None:
        if self.is_running:
            return
        pending = [i for i in self.queue if i.status == QueueStatus.IN_QUEUE]
        if not pending:
            return
        self.stop_requested = False
        self.is_running     = True
        App.place_stop_button()
        prevent_sleep()
        self._process_next()

    def stop(self) -> None:
        self.stop_requested = True
        self.is_running     = False
        if self.current_item and self.current_item.status == QueueStatus.UPSCALING:
            self.current_item.timer_active = False
            self.current_item.status       = QueueStatus.STOPPED
            update_queue_card_status(self.current_item)
        stop_upscale_process()
        allow_sleep()
        App.place_upscale_button()

    def _process_next(self) -> None:
        if self.stop_requested:
            self.is_running = False
            allow_sleep()
            App.place_upscale_button()
            return

        pending = [i for i in self.queue if i.status == QueueStatus.IN_QUEUE]
        if not pending:
            self.is_running   = False
            self.current_item = None
            allow_sleep()
            App.place_upscale_button()
            show_completion_notification()
            return

        item              = pending[0]
        self.current_item = item
        item.status       = QueueStatus.UPSCALING
        item.start_time   = time_now()
        item.timer_active = True
        update_queue_card_status(item)
        tick_item_timer(item, self.root)

        worker_thread = Thread(target = self._execute_item, args = (item,), daemon = True)
        worker_thread.start()

    def _execute_item(self, item: QueueItem) -> None:
        try:
            if not os_path_exists(item.file_path):
                raise FileNotFoundError(f"File not found: {item.file_path}")

            if item.is_video:
                upscale_video(
                    process_status_q            = app_state.process_status_q,
                    video_frames_and_info_q     = app_state.video_frames_and_info_q,
                    event_stop_upscale_process  = app_state.event_stop_upscale_process,
                    video_path                  = item.file_path,
                    file_number                 = 1,
                    selected_output_path        = item.output_path,
                    selected_AI_model           = item.ai_model,
                    selected_sharpening_amount  = item.sharpening_amount,
                    selected_AI_multithreading  = item.ai_multithreading,
                    selected_gpu                = item.gpu,
                    input_resize_factor         = item.input_resize_factor,
                    output_resize_factor        = item.output_resize_factor,
                    tiles_resolution            = item.tiles_resolution,
                    selected_video_extension    = item.video_extension,
                    selected_video_codec        = item.video_codec,
                    selected_keep_frames        = item.keep_frames
                )
            else:
                ai_instance = AI_upscale(item.ai_model, item.gpu, item.input_resize_factor, item.tiles_resolution)
                upscale_image(
                    process_status_q            = app_state.process_status_q,
                    image_path                  = item.file_path,
                    file_number                 = 1,
                    selected_output_path        = item.output_path,
                    AI_instance                 = ai_instance,
                    selected_AI_model           = item.ai_model,
                    selected_image_extension    = item.image_extension,
                    input_resize_factor         = item.input_resize_factor,
                    output_resize_factor        = item.output_resize_factor,
                    selected_sharpening_amount  = item.sharpening_amount
                )

            item.end_time        = time_now()
            item.elapsed_seconds = int(item.end_time - item.start_time)
            item.timer_active    = False

            if app_state.event_stop_upscale_process.is_set() or self.stop_requested:
                item.status = QueueStatus.STOPPED
            else:
                item.status = QueueStatus.COMPLETED

        except Exception as e:
            item.end_time        = time_now()
            item.elapsed_seconds = int(item.end_time - item.start_time)
            item.timer_active    = False
            item.status          = QueueStatus.ERROR
            item.error_message   = str(e)
            print(f"[AsyncQueueEngine] Error upscaling {item.file_path}: {e}")

        self.root.after(0, lambda: self._on_item_finished(item))

    def _on_item_finished(self, item: QueueItem) -> None:
        update_queue_card_status(item)
        if item.timer_label and item.timer_label.winfo_exists():
            item.timer_label.configure(text = f"⏱ {item.get_formatted_time()}")
        self._process_next()


# IMAGES ------------------------------

def upscale_image(
        process_status_q:           multiprocessing_Queue,
        image_path:                 str, 
        file_number:                int,
        selected_output_path:       str,
        AI_instance:                AI_upscale,
        selected_AI_model:          str,
        selected_image_extension:   str,
        input_resize_factor:        float, 
        output_resize_factor:       float,
        selected_sharpening_amount: float
        ) -> None:
    
    write_process_status(process_status_q, f"{file_number}. Upscaling image")

    starting_image = image_read(image_path)
    upscaled_image_path = prepare_output_image_filename(image_path, selected_output_path, selected_AI_model, input_resize_factor, output_resize_factor, selected_image_extension, selected_sharpening_amount)
    
    upscaled_image = AI_instance.AI_orchestration(starting_image)
    upscaled_image = resize_with_output_factor(upscaled_image, output_resize_factor) 

    if selected_sharpening_amount > 0:
        sharpen_and_save(
            target_path    = upscaled_image_path, 
            upscaled_image = upscaled_image, 
            amount         = selected_sharpening_amount, 
            file_extension = selected_image_extension
        )
    else:
        image_write(
            file_path      = upscaled_image_path, 
            file_data      = upscaled_image, 
            file_extension = selected_image_extension
        )


# VIDEOS ------------------------------

def upscale_video_frames_async(
        video_frames_and_info_q:    multiprocessing_Queue,
        event_stop_upscale_process: multiprocessing_Event,
        video_upscale_task:         VideoUpscaleTask,
        frame_chunk:                list[tuple[str, str]]
        ) -> None:
    
    process_pid = os_getpid()
    psutil_Process(process_pid).nice(psutil_IDLE_PRIORITY_CLASS)

    opencv_setNumThreads(1)

    AI_instance = AI_upscale(
        selected_AI_model   = video_upscale_task.selected_AI_model, 
        selected_gpu        = video_upscale_task.selected_gpu, 
        input_resize_factor = video_upscale_task.input_resize_factor, 
        tiles_resolution    = video_upscale_task.tiles_resolution
    )

    for input_path, output_path in frame_chunk:
        if event_stop_upscale_process.is_set():
            break

        start_timer = timer()
        starting_frame = image_read(input_path)
        upscaled_frame = AI_instance.AI_orchestration(starting_frame)

        end_timer       = timer()
        processing_time = round((end_timer - start_timer), 3)

        success = False
        while not success:
            try:
                video_frames_and_info_q.put_nowait(
                    {
                        "upscaled_frame":      upscaled_frame,
                        "upscaled_frame_path": output_path,
                        "processing_time":     processing_time
                    }
                )
                success = True
                break
            except Full:
                sleep(0.1)

def upscale_video(
        process_status_q:           multiprocessing_Queue,
        video_frames_and_info_q:    multiprocessing_Queue,
        event_stop_upscale_process: multiprocessing_Event,
        video_path:                 str, 
        file_number:                int,
        selected_output_path:       str,
        selected_AI_model:          str,
        selected_sharpening_amount: float,
        selected_AI_multithreading: int,
        selected_gpu:               str,
        input_resize_factor:        float,
        output_resize_factor:       float,
        tiles_resolution:           int, 
        selected_video_extension:   str,
        selected_video_codec:       str,
        selected_keep_frames:       bool,
        ) -> None:

    def create_dir(name_dir: str) -> None:
        if os_path_exists(name_dir):     remove_directory(name_dir)
        if not os_path_exists(name_dir): os_makedirs(name_dir, mode=0o777)

        if sys.platform == "win32":
            try:
                win32_SetFileAttributes(name_dir, win32_FILE_ATTRIBUTE_NOT_CONTENT_INDEXED)
            except Exception:
                pass

            desktop_ini = os_path_join(name_dir, "desktop.ini")
            try:
                with open(desktop_ini, "w", encoding="utf-8") as f: f.write("[.ShellClassInfo]\nNoIndexing=1\n")
                win32_SetFileAttributes(name_dir,    win32_FILE_ATTRIBUTE_SYSTEM)
                win32_SetFileAttributes(desktop_ini, win32_FILE_ATTRIBUTE_HIDDEN)
            except Exception:
                pass

    def get_frames_for_resume(target_directory: str, selected_AI_model: str) -> list[str]:
        if not os_path_exists(target_directory): return []
        directory_files      = os_listdir(target_directory)
        upscaled_frames_path = [f for f in directory_files if selected_AI_model in f]
        if len(upscaled_frames_path) <= 1: return []
        original_frames_path = [f for f in directory_files if f.endswith('.jpg') and selected_AI_model not in f]
        return natsorted([os_path_join(target_directory, f) for f in original_frames_path])

    def extract_video_frames(
            process_status_q:           multiprocessing_Queue,
            event_stop_upscale_process: multiprocessing_Event,
            file_number:                int,
            target_directory:           str,
            video_path:                 str,
            ) -> list[str]:

        extracted_frame_count = [0]
        video_capture       = opencv_VideoCapture(video_path)
        video_frames_number = int(video_capture.get(CAP_PROP_FRAME_COUNT))
        video_fps           = sanitize_fps(video_capture.get(CAP_PROP_FPS))
        video_capture.release()

        create_dir(target_directory)

        output_pattern = os_path_join(target_directory, "frame_%03d.jpg")
        extraction_command = [
            FFMPEG_EXE_PATH,
            "-y",
            "-loglevel",   "error",
            "-progress",   "pipe:1",
            "-nostats",
            "-threads",    "0",
            "-err_detect", "ignore_err",
            "-hwaccel",    "auto",
            "-i",          video_path,
            "-vf",         f"fps={video_fps}",
            "-an",
            "-qscale:v",   "3",
            output_pattern
        ]

        startupinfo = get_subprocess_startupinfo()
        ffmpeg_process = None
        try:
            ffmpeg_process = run_ffmpeg_with_progress(
                command          = extraction_command,
                frame_counter    = extracted_frame_count,
                total_frames     = video_frames_number,
                status_prefix    = f"{file_number}. Extracting video frames",
                process_status_q = process_status_q,
                event_stop       = event_stop_upscale_process,
                startupinfo      = startupinfo,
                idle_priority    = True,
            )
            if ffmpeg_process is None:
                return []
        except Exception as e:
            write_process_status(process_status_q, f"{ERROR_STATUS} Frame extraction failed: {e}")
            if ffmpeg_process: ffmpeg_process.kill()
            return []

        return [
            os_path_join(target_directory, f)
            for f in natsorted(os_listdir(target_directory))
            if f.endswith(".jpg") and f.startswith("frame_")
        ]

    def calculate_time_to_complete_video(time_for_frame: float, remaining_frames: int) -> str:
        remaining_time = time_for_frame * remaining_frames
        hours_left   = remaining_time // 3600
        minutes_left = (remaining_time % 3600) // 60
        seconds_left = round((remaining_time % 3600) % 60)

        time_left = ""
        if int(hours_left) > 0:   time_left = f"{int(hours_left):02d}h"
        if int(minutes_left) > 0: time_left = f"{time_left}{int(minutes_left):02d}m"
        if seconds_left > 0:      time_left = f"{time_left}{seconds_left:02d}s"
        return time_left        

    def update_video_process_status(
            process_status_q:        multiprocessing_Queue, 
            file_number:             int,
            upscaled_count:          int,
            extracted_frames_number: int,
            average_processing_time: float
            ) -> None:

        frames_left = extracted_frames_number - upscaled_count
        time_left   = calculate_time_to_complete_video(average_processing_time, frames_left)

        if time_left != "":
            percent = int((upscaled_count / extracted_frames_number) * 100)
            write_process_status(process_status_q, f"{file_number}. Upscaling video {percent}% ({time_left})")

    def manage_upscaled_frames_save_on_disk(
            process_status_q:                multiprocessing_Queue,
            video_frames_and_info_q:         multiprocessing_Queue,
            event_stop_upscale_process:      multiprocessing_Event,
            event_stop_upscaled_save_thread: multiprocessing_Event,
            file_number:                     int,
            video_upscale_task:              VideoUpscaleTask,
            ) -> None:

        opencv_setNumThreads(1)

        def _internal_save_frame(upscaled_frame, upscaled_frame_path, selected_sharpening_amount):
            if selected_sharpening_amount > 0:
                sharpen_and_save(upscaled_frame_path, upscaled_frame, selected_sharpening_amount)
            else:
                image_write(upscaled_frame_path, upscaled_frame, jpeg_quality=90)

        current_upscaled_count = video_upscale_task.upscaled_frames_counter
        UPDATE_STATUS_TIMER    = 3.0
        processing_times_list  = []
        last_update_time       = timer()

        with ThreadPoolExecutor(max_workers=4) as executor:
            threads_set = set()

            while True:
                if event_stop_upscale_process.is_set():
                    break

                if event_stop_upscaled_save_thread.is_set() and video_frames_and_info_q.empty():
                    break

                try:
                    item = video_frames_and_info_q.get_nowait()
                    current_upscaled_count += 1
                except Empty:
                    sleep(0.1)
                    continue

                upscaled_frame      = item["upscaled_frame"]
                upscaled_frame_path = item["upscaled_frame_path"]
                processing_time     = item["processing_time"]

                processing_times_list.append(processing_time / video_upscale_task.optimal_threads_number)

                threads_set.add(
                    executor.submit(
                        _internal_save_frame,
                        upscaled_frame,
                        upscaled_frame_path,
                        video_upscale_task.selected_sharpening_amount
                    )
                )

                now = timer()
                if now - last_update_time >= UPDATE_STATUS_TIMER:
                    last_update_time = now
                    done_threads = {t for t in threads_set if t.done()}
                    threads_set -= done_threads

                    if processing_times_list:
                        update_video_process_status(
                            process_status_q        = process_status_q,
                            file_number             = file_number,
                            upscaled_count          = current_upscaled_count,
                            extracted_frames_number = video_upscale_task.extracted_frames_number,
                            average_processing_time = numpy_mean(processing_times_list)
                        )
                        processing_times_list = []

            for t in threads_set: t.result()

    def upscale_video_frames(
            process_status_q:           multiprocessing_Queue,
            video_frames_and_info_q:    multiprocessing_Queue,
            event_stop_upscale_process: multiprocessing_Event,
            file_number:                int,
            video_upscale_task:         VideoUpscaleTask
            ) -> None:

        event_stop_upscaled_save_thread = multiprocessing_Event()
        
        if not video_upscale_task.frames_paths_to_upscale:
            write_process_status(process_status_q, f"{file_number}. All frames already upscaled!")
            event_stop_upscaled_save_thread.set()
            return
        else:
            save_thread = Thread(
                target = manage_upscaled_frames_save_on_disk,
                args = (
                    process_status_q, 
                    video_frames_and_info_q, 
                    event_stop_upscale_process,
                    event_stop_upscaled_save_thread,
                    file_number, 
                    video_upscale_task
                )
            )
            save_thread.start()
            
            write_process_status(process_status_q, f"{file_number}. Upscaling video ({video_upscale_task.optimal_threads_number} threads)")
            with multiprocessing_Pool(video_upscale_task.optimal_threads_number) as pool:
                pool.starmap(
                    upscale_video_frames_async,
                    zip(
                        repeat(video_frames_and_info_q),
                        repeat(event_stop_upscale_process),
                        repeat(video_upscale_task),
                        video_upscale_task.frames_chunks_list,
                    )
                )

            write_process_status(process_status_q, f"{file_number}. Finalizing upscaling")
            event_stop_upscaled_save_thread.set()
            save_thread.join(timeout=30)

    def encode_upscaled_video(process_status_q: multiprocessing_Queue, video_upscale_task: VideoUpscaleTask) -> None:
        encoded_frame_count = [0]
        delete_file(video_upscale_task.ffmpeg_txt_file_path)

        with os_fdopen(os_open(video_upscale_task.ffmpeg_txt_file_path, os_O_WRONLY | os_O_CREAT, 0o777), 'w', encoding="utf-8") as txt:
            for frame_path in video_upscale_task.upscaled_frame_paths:
                if os_path_exists(frame_path):
                    safe_path = os_path_abspath(frame_path).replace("\\", "/").replace("'", "'\\''")
                    txt.write(f"file '{safe_path}' \n")

        codecs_to_try = [video_upscale_task.effective_codec, "libx264"]
        total_frames = video_upscale_task.extracted_frames_number
        startupinfo = get_subprocess_startupinfo()

        for current_codec in codecs_to_try:
            encoded_frame_count[0] = 0
            ffmpeg_process = None

            try:
                encoding_command = [
                    str(FFMPEG_EXE_PATH),
                    "-y",
                    "-loglevel",   "error",
                    "-progress",   "pipe:1",
                    "-nostats",
                    "-f",          "concat",
                    "-safe",       "0",
                    "-r",          str(video_upscale_task.video_fps),
                    "-i",          str(video_upscale_task.ffmpeg_txt_file_path),
                    "-i",          str(video_upscale_task.video_path),
                    "-map",        "0:v:0",
                    "-map",        "1:a?",
                    "-c:v",        str(current_codec),
                    "-c:a",        "copy",
                    "-g",          str(video_upscale_task.video_fps),
                    "-vf",         f"scale={video_upscale_task.target_width}:{video_upscale_task.target_height},format=yuv420p",
                    "-color_range","tv",
                    "-movflags",   "+faststart",
                    "-b:v",        "50000k",
                    str(video_upscale_task.video_output_path)
                ]

                ffmpeg_process = run_ffmpeg_with_progress(
                    command          = encoding_command,
                    frame_counter    = encoded_frame_count,
                    total_frames     = total_frames,
                    status_prefix    = f"{file_number}. Encoding upscaled video",
                    process_status_q = process_status_q,
                    event_stop       = event_stop_upscale_process,
                    startupinfo      = startupinfo,
                    idle_priority    = True,
                )
                if ffmpeg_process is None:
                    return

                if ffmpeg_process.returncode != 0:
                    raise RuntimeError(f"ffmpeg exited with code {ffmpeg_process.returncode}")

                delete_file(video_upscale_task.ffmpeg_txt_file_path)
                break

            except Exception as e:
                if ffmpeg_process:
                    ffmpeg_process.kill()
                    try:
                        ffmpeg_process.wait(timeout=10)
                    except subprocess_TimeoutExpired:
                        pass
                if current_codec != "libx264":
                    write_process_status(process_status_q, f"{file_number}. Encoding upscaled video (x264 fallback)")
                    delete_file(video_upscale_task.video_output_path)
                    continue
                else:
                    raise RuntimeError(f"Video encoding failed with all codecs: {e}")

    # Orchestration inside upscale_video
    video_upscale_task = VideoUpscaleTask(
        video_path                  = video_path,
        selected_output_path        = selected_output_path,
        selected_AI_model           = selected_AI_model,
        selected_AI_multithreading  = selected_AI_multithreading,
        selected_gpu                = selected_gpu,
        tiles_resolution            = tiles_resolution,
        input_resize_factor         = input_resize_factor,
        output_resize_factor        = output_resize_factor,
        selected_sharpening_amount  = selected_sharpening_amount,
        selected_video_extension    = selected_video_extension,
        selected_video_codec        = selected_video_codec
    )
        
    extracted_frames_paths = get_frames_for_resume(video_upscale_task.target_directory, video_upscale_task.selected_AI_model)

    if extracted_frames_paths:
        write_process_status(process_status_q, f"{file_number}. Resume video upscaling")
    else:
        write_process_status(process_status_q, f"{file_number}. Extracting video frames")
        extracted_frames_paths = extract_video_frames(
            process_status_q           = process_status_q,
            event_stop_upscale_process = event_stop_upscale_process,
            file_number                = file_number,
            target_directory           = video_upscale_task.target_directory,
            video_path                 = video_path
        )
    
    if not extracted_frames_paths: return

    video_upscale_task._complete_init(extracted_frames_paths)

    write_process_status(process_status_q, f"{file_number}. Upscaling video") 
    upscale_video_frames(
        process_status_q           = process_status_q, 
        video_frames_and_info_q    = video_frames_and_info_q,
        event_stop_upscale_process = event_stop_upscale_process,
        file_number                = file_number,
        video_upscale_task         = video_upscale_task
    )

    if event_stop_upscale_process.is_set(): return
    write_process_status(process_status_q, f"{file_number}. Encoding upscaled video")
    encode_upscaled_video(process_status_q, video_upscale_task)

    if selected_keep_frames == False:
        write_process_status(process_status_q, f"{file_number}. Removing video frames")
        if os_path_exists(video_upscale_task.target_directory): remove_directory(video_upscale_task.target_directory)


# GUI widgets -----------------------

def lerp_hex(color_a: str, color_b: str, t: float) -> str:
    a = (int(color_a[1:3], 16), int(color_a[3:5], 16), int(color_a[5:7], 16))
    b = (int(color_b[1:3], 16), int(color_b[3:5], 16), int(color_b[5:7], 16))
    r, g, blue = (round(a[i] + (b[i] - a[i]) * t) for i in range(3))
    return f"#{r:02X}{g:02X}{blue:02X}"

class MessageBox(CTkToplevel):

    def __init__(
            self,
            messageType: str,
            title: str,
            subtitle: str,
            default_value: str,
            option_list: list,
            ) -> None:

        super().__init__()
        self.configure(fg_color = background_color)

        self._messageType = messageType
        self._title       = title        
        self._subtitle    = subtitle
        self._default_value = default_value
        self._option_list   = option_list
        self._ctkwidgets_index = 0

        self.title('')
        self.lift()
        self.attributes("-topmost", True)
        self.protocol("WM_DELETE_WINDOW", self._on_closing)
        self.after(10, self._create_widgets)
        self.resizable(False, False)
        self.grab_set()

    def _ok_event(self, event = None) -> None:
        self.grab_release()
        self.destroy()

    def _on_closing(self) -> None:
        self.grab_release()
        self.destroy()

    def createEmptyLabel(self) -> CTkLabel:
        return CTkLabel(
            master   = self,
            fg_color = "transparent",
            width    = 500,
            height   = 17,
            text     = ''
        )

    def placeInfoMessageTitleSubtitle(self) -> None:
        spacingLabel1 = self.createEmptyLabel()
        spacingLabel2 = self.createEmptyLabel()

        title_subtitle_text_color = UI_ACCENT_COLOR if self._messageType == "info" else "#FF5C5C"

        titleLabel = CTkLabel(
            master     = self,
            width      = 500,
            anchor     = 'w',
            justify    = "left",
            fg_color   = "transparent",
            text_color = title_subtitle_text_color,
            font       = bold22,
            text       = self._title
            )
        
        if self._default_value != None:
            defaultLabel = CTkLabel(
                master     = self,
                width      = 500,
                anchor     = 'w',
                justify    = "left",
                fg_color   = "transparent",
                text_color = CARD_MUTED_COLOR,
                font       = bold17,
                text       = f"Default: {self._default_value}"
                )
        
        subtitleLabel = CTkLabel(
            master     = self,
            width      = 500,
            anchor     = 'w',
            justify    = "left",
            fg_color   = "transparent",
            text_color = CARD_VALUE_COLOR,
            font       = bold14,
            text       = self._subtitle
            )
        
        spacingLabel1.grid(row = self._ctkwidgets_index, column = 0, columnspan = 2, padx = 0, pady = 0, sticky = "ew")
        self._ctkwidgets_index += 1
        titleLabel.grid(row = self._ctkwidgets_index, column = 0, columnspan = 2, padx = 25, pady = 0, sticky = "ew")
        
        if self._default_value != None:
            self._ctkwidgets_index += 1
            defaultLabel.grid(row = self._ctkwidgets_index, column = 0, columnspan = 2, padx = 25, pady = 0, sticky = "ew")
        
        self._ctkwidgets_index += 1
        subtitleLabel.grid(row = self._ctkwidgets_index, column = 0, columnspan = 2, padx = 25, pady = 0, sticky = "ew")
        
        self._ctkwidgets_index += 1
        spacingLabel2.grid(row = self._ctkwidgets_index, column = 0, columnspan = 2, padx = 0, pady = 0, sticky = "ew")

    def placeInfoMessageOptionsText(self) -> None:
        for option_text in self._option_list:
            optionLabel = CTkLabel(
                master        = self,
                width         = 600,
                height        = 45,
                anchor        = 'w',
                justify       = "left",
                text_color    = CARD_VALUE_COLOR,
                fg_color      = CARD_BACKGROUND_COLOR,
                bg_color      = "transparent",
                font          = bold13,
                text          = option_text,
                corner_radius = 10,
            )
            self._ctkwidgets_index += 1
            optionLabel.grid(row = self._ctkwidgets_index, column = 0, columnspan = 2, padx = 25, pady = 4, sticky = "ew")

        spacingLabel3 = self.createEmptyLabel()
        self._ctkwidgets_index += 1
        spacingLabel3.grid(row = self._ctkwidgets_index, column = 0, columnspan = 2, padx = 0, pady = 0, sticky = "ew")

    def _copy_log_to_clipboard(self, copy_button: CTkButton) -> None:
        self.clipboard_clear()
        self.clipboard_append("\n".join(self._option_list))
        self.update()
        copy_button.configure(text = "Copied!")

    def placeInfoMessageOkButton(self) -> None:
        self._ctkwidgets_index += 1
        button_row = CTkFrame(self, fg_color = "transparent")
        button_row.grid(row = self._ctkwidgets_index, column = 0, columnspan = 2, padx = (10, 20), pady = (10, 20), sticky = "e")

        if self._messageType == "error":
            copy_button = CTkButton(
                master  = button_row,
                text    = 'Copy log',
                width   = 125,
                font          = bold11,
                border_width  = 2,
                corner_radius = UI_CORNER_RADIUS,
                fg_color      = CARD_BACKGROUND_COLOR,
                hover_color   = widget_background_color,
                text_color    = "#E0E0E0",
                border_color  = UI_ACCENT_COLOR
            )
            copy_button.configure(command = lambda: self._copy_log_to_clipboard(copy_button))
            copy_button.pack(side = "left", padx = (0, 10))

        ok_button = CTkButton(
            master  = button_row,
            command = self._ok_event,
            text    = 'OK',
            width   = 125,
            font          = bold11,
            border_width  = 2,
            corner_radius = UI_CORNER_RADIUS,
            fg_color      = CARD_BACKGROUND_COLOR,
            hover_color   = widget_background_color,
            text_color    = "#E0E0E0",
            border_color  = UI_ACCENT_COLOR
        )
        ok_button.pack(side = "left")

    def _create_widgets(self) -> None:
        self.grid_columnconfigure((0, 1), weight=1)
        self.rowconfigure(0, weight=1)
        self.placeInfoMessageTitleSubtitle()
        self.placeInfoMessageOptionsText()
        self.placeInfoMessageOkButton()


# ASYNC FILE WIDGET -------------------

class FileWidget(CTkScrollableFrame):

    def __init__(
            self, 
            master,
            selected_file_list: list[str],
            upscale_factor       = 1,
            input_resize_factor  = 0,
            output_resize_factor = 0,
            **kwargs
            ) -> None:
        
        super().__init__(master, **kwargs)
        self.grid_columnconfigure(0, weight = 1)

        self.upscale_factor       = upscale_factor
        self.input_resize_factor  = input_resize_factor
        self.output_resize_factor = output_resize_factor

        self.index_row = 1
        self.queue_items: list[QueueItem] = []
        self.add_clean_button()
        self.add_files(selected_file_list)

    def _destroy_(self) -> None:
        if app_state is not None and app_state.queue_engine is not None and app_state.queue_engine.is_running:
            return
        self.queue_items = []
        if app_state is not None:
            if app_state.queue_engine:
                app_state.queue_engine.clear()
            app_state.file_widget = None
            app_state.selected_file_list = []
        self.destroy()
        App.place_loadFile_section()

    def add_files(self, new_files: list[str]) -> None:
        for file_path in new_files:
            item = self._create_file_card(file_path)
            if item is not None:
                self.queue_items.append(item)
                if app_state and app_state.queue_engine:
                    app_state.queue_engine.add_item(item)

    def add_clean_button(self) -> None:
        button = CTkButton(
            master        = self, 
            command       = self._destroy_,
            text          = "CLEAN",
            image         = clear_icon,
            width         = 90, 
            height        = 28,
            font          = bold11,
            border_width  = 2,
            corner_radius = UI_CORNER_RADIUS,
            fg_color      = "#282828",
            text_color    = "#E0E0E0",
            border_color  = UI_ACCENT_COLOR
        )
        button.grid(row = 0, column = 2, pady = (7, 7), padx = (0, 7))

    def _create_file_card(self, file_path: str) -> Optional[QueueItem]:
        is_video, width, height, num_frames, frame_rate = self._read_media_properties(file_path)
        file_icon = self.extract_file_icon(file_path)

        # Snapshot current settings for this specific item
        vram_multiplier = VRAM_model_usage.get(get_current_ai_model(), 1)
        try:
            vram_limiter_val = int(float(str(app_state.selected_VRAM_limiter.get())))
        except Exception:
            vram_limiter_val = 4
        # Floor to a multiple of 64: leaves headroom because other apps (Explorer ~1GB, browsers ~0.5GB) reserve VRAM too
        tiles_res = max(64, (int(vram_multiplier * vram_limiter_val * 100) // 64) * 64)

        try:
            in_factor = int(float(str(app_state.selected_input_resize_factor.get()))) / 100
        except Exception:
            in_factor = 0.5

        try:
            out_factor = int(float(str(app_state.selected_output_resize_factor.get()))) / 100
        except Exception:
            out_factor = 1.0

        # Output path: ALWAYS use a real folder path, never the placeholder string
        selected_path = app_state.selected_output_path.get() if app_state and app_state.selected_output_path else ""
        if not selected_path or selected_path == OUTPUT_PATH_CODED:
            concrete_output_path = os_path_dirname(os_path_abspath(file_path))
        else:
            concrete_output_path = selected_path

        selected_model   = get_current_ai_model()
        selected_sharp   = get_current_sharpening_amount()
        selected_threads = get_current_ai_multithreading()

        item = QueueItem(
            id                   = f"item_{timer()}_{len(self.queue_items)}",
            file_path            = file_path,
            output_path          = concrete_output_path,
            is_video             = is_video,
            ai_model             = selected_model,
            sharpening_amount    = selected_sharp,
            ai_multithreading    = selected_threads,
            input_resize_factor  = in_factor,
            output_resize_factor = out_factor,
            gpu                  = GPU.device_id_for(app_state.preferences.gpu),
            tiles_resolution     = tiles_res,
            image_extension      = app_state.preferences.image_extension,
            video_extension      = app_state.preferences.video_extension,
            video_codec          = app_state.preferences.video_codec,
            keep_frames          = app_state.preferences.keep_frames
        )

        card = CTkFrame(self, fg_color = CARD_BACKGROUND_COLOR, corner_radius = 12, border_width = 2, border_color = CARD_BORDER_COLOR)
        card.grid(row = self.index_row, column = 0, columnspan = 3, padx = 6, pady = (3, 9), sticky = "ew")
        card.grid_columnconfigure(1, weight = 1)
        item.card_frame = card

        # Thumbnail on the left
        thumbnail = CTkLabel(card, text = "", image = file_icon)
        thumbnail.grid(row = 0, column = 0, padx = (10, 10), pady = 10, sticky = "nw")

        # Remove single card button (X) on the top-right
        def on_remove_card():
            if app_state and app_state.queue_engine:
                app_state.queue_engine.remove_item(item)
            if item in self.queue_items:
                self.queue_items.remove(item)
            if not self.queue_items:
                self._destroy_()

        remove_button = CTkButton(
            card, 
            command = on_remove_card, 
            text = "✕", 
            width = 22, 
            height = 22, 
            font = bold11, 
            fg_color = "transparent", 
            hover_color = "#8C3B3B", 
            border_width = 1, 
            border_color = MESSAGE_ERROR_COLOR, 
            text_color = MESSAGE_ERROR_COLOR, 
            corner_radius = UI_CORNER_RADIUS
        )
        remove_button.grid(row = 0, column = 2, padx = (0, 8), pady = 10, sticky = "ne")

        # Content column
        content = CTkFrame(card, fg_color = "transparent")
        content.grid(row = 0, column = 1, sticky = "ew", padx = (0, 6), pady = 8)
        content.grid_columnconfigure(0, weight = 1)

        # Line 1: File name alone, full width
        name_label = CTkLabel(
            content, 
            text = os_path_basename(file_path), 
            font = bold13, 
            text_color = CARD_TITLE_COLOR, 
            anchor = "w", 
            justify = "left"
        )
        name_label.grid(row = 0, column = 0, sticky = "ew", pady = (0, 2))

        # Line 2: Source dimensions + Status badge + Live timer
        meta_row = CTkFrame(content, fg_color = "transparent")
        meta_row.grid(row = 1, column = 0, sticky = "w", pady = (0, 5))

        source_meta_str = self._format_source_meta(is_video, width, height, num_frames, frame_rate)
        meta_label = CTkLabel(
            meta_row, 
            text = source_meta_str, 
            font = bold11, 
            text_color = CARD_MUTED_COLOR, 
            anchor = "w"
        )
        meta_label.pack(side = "left", padx = (0, 8))

        status_label = CTkLabel(
            meta_row, 
            text = QueueStatus.IN_QUEUE.value, 
            font = bold10, 
            width = 68, 
            height = 18, 
            corner_radius = 5, 
            fg_color = "#2B2B2B", 
            text_color = "#A0A0A0"
        )
        status_label.pack(side = "left", padx = (0, 8))
        item.status_label = status_label

        timer_label = CTkLabel(
            meta_row, 
            text = "⏱ 00:00:00", 
            font = bold11, 
            text_color = CARD_MUTED_COLOR
        )
        timer_label.pack(side = "left")
        item.timer_label = timer_label

        # Line 3: Specific settings assigned to this item
        in_pct  = int(in_factor * 100)
        out_pct = int(out_factor * 100)

        aspect_ratio = width / height if height else 1.0
        ai_in_w = round((width * in_factor) / 2) * 2
        ai_in_h = round((ai_in_w / aspect_ratio) / 2) * 2 if aspect_ratio else round(height * in_factor)

        uf = get_model_upscale_factor(selected_model)
        final_w = round((ai_in_w * uf * out_factor) / 2) * 2
        final_h = round((final_w / aspect_ratio) / 2) * 2 if aspect_ratio else round(ai_in_h * uf * out_factor)

        sharp_name = {0: "OFF", 0.3: "Low", 0.5: "High"}.get(selected_sharp, f"{selected_sharp}")
        format_name = f"{item.video_extension} ({item.video_codec})" if is_video else item.image_extension

        settings_frame = CTkFrame(content, fg_color = "#151515", corner_radius = 6)
        settings_frame.grid(row = 2, column = 0, sticky = "ew", pady = (0, 5), ipady = 2)
        settings_frame.grid_columnconfigure(0, weight = 1)

        chips_line1 = CTkLabel(
            settings_frame,
            text = f"Model: {selected_model}  •  Sharp: {sharp_name}  •  Format: {format_name}",
            font = bold10,
            text_color = CARD_ACCENT_COLOR,
            anchor = "w",
            justify = "left"
        )
        chips_line1.grid(row = 0, column = 0, sticky = "w", padx = 8, pady = (2, 0))

        chips_line2 = CTkLabel(
            settings_frame,
            text = f"Scale: {in_pct}% ({ai_in_w}×{ai_in_h}) ➔ x{uf} ➔ {out_pct}% ({final_w}×{final_h})",
            font = bold10,
            text_color = CARD_VALUE_COLOR,
            anchor = "w",
            justify = "left"
        )
        chips_line2.grid(row = 1, column = 0, sticky = "w", padx = 8, pady = (0, 2))

        # Line 4: Destination Folder Selector Row (always showing actual directory)
        path_box = CTkFrame(content, fg_color = "#111111", corner_radius = 6, height = 24)
        path_box.grid(row = 3, column = 0, sticky = "ew", pady = (0, 2))
        path_box.grid_columnconfigure(1, weight = 1)

        path_icon = CTkLabel(path_box, text = "📁", font = bold11, text_color = CARD_MUTED_COLOR, width = 16)
        path_icon.grid(row = 0, column = 0, padx = (6, 2), sticky = "w")

        path_var = StringVar(value = item.output_path)
        path_entry = CTkEntry(
            path_box, 
            textvariable = path_var, 
            font = bold10, 
            height = 20, 
            border_width = 0, 
            fg_color = "transparent", 
            text_color = CARD_VALUE_COLOR
        )
        path_entry.grid(row = 0, column = 1, sticky = "ew", padx = (2, 2))
        item.path_entry = path_entry

        path_var.trace_add("write", lambda *args: setattr(item, 'output_path', path_var.get()))

        def pick_item_output():
            chosen = filedialog.askdirectory(initialdir = item.output_path)
            if chosen:
                path_var.set(chosen)
                item.output_path = chosen

        browse_btn = CTkButton(
            path_box, 
            text = "Browse", 
            width = 48, 
            height = 18, 
            font = bold9, 
            fg_color = "#282828", 
            hover_color = "#3A3A3A", 
            corner_radius = 4,
            command = pick_item_output
        )
        browse_btn.grid(row = 0, column = 2, padx = (2, 4), pady = 2)

        self.index_row += 1
        return item

    @cache
    def extract_file_icon(self, file_path: str) -> CTkImage:
        max_size = 60
        if check_if_file_is_video(file_path):
            video_cap  = opencv_VideoCapture(file_path)
            ret, frame = video_cap.read()
            video_cap.release()
            if not ret or frame is None:
                return CTkImage(pillow_image_open(find_by_relative_path(f"Assets{os_separator}info_icon.png")), size=(60, 60))
            source_icon = opencv_cvtColor(frame, COLOR_BGR2RGB)
        else:
            source_icon = opencv_cvtColor(image_read(file_path), COLOR_BGR2RGB)

        ratio       = min(max_size / source_icon.shape[0], max_size / source_icon.shape[1])
        new_width   = int(source_icon.shape[1] * ratio)
        new_height  = int(source_icon.shape[0] * ratio)
        source_icon = opencv_resize(source_icon, (new_width, new_height))
        return CTkImage(pillow_image_fromarray(source_icon, mode="RGB"), size = (new_width, new_height))

    def _read_media_properties(self, file_path: str) -> tuple[bool, int, int, int, float]:
        if check_if_file_is_video(file_path):
            cap        = opencv_VideoCapture(file_path)
            width      = round(cap.get(CAP_PROP_FRAME_WIDTH))
            height     = round(cap.get(CAP_PROP_FRAME_HEIGHT))
            num_frames = int(cap.get(CAP_PROP_FRAME_COUNT))
            frame_rate = sanitize_fps(cap.get(CAP_PROP_FPS))
            cap.release()
            return True, width, height, num_frames, frame_rate

        height, width = get_image_resolution(image_read(file_path))
        return False, width, height, 0, 0.0

    def _format_source_meta(self, is_video: bool, width: int, height: int, num_frames: int, frame_rate: float) -> str:
        if not is_video:
            return f"{width}×{height}"
        duration = num_frames / frame_rate if frame_rate else 0
        minutes  = int(duration / 60)
        seconds  = round(duration % 60)
        return f"{minutes}m {seconds}s  |  {width}×{height}  |  {round(frame_rate, 1)} fps"

    def get_selected_file_list(self) -> list[str]:
        return [i.file_path for i in self.queue_items]

    def set_upscale_factor(self, upscale_factor) -> None:
        self.upscale_factor = upscale_factor

    def set_input_resize_factor(self, input_resize_factor) -> None:
        self.input_resize_factor = input_resize_factor

    def set_output_resize_factor(self, output_resize_factor) -> None:
        self.output_resize_factor = output_resize_factor


# GUI state & validation -----------------

def get_values_for_file_widget() -> tuple:
    upscale_factor = get_upscale_factor()

    try:
        input_resize_factor = int(float(str(app_state.selected_input_resize_factor.get())))
    except Exception:
        input_resize_factor = 0

    try:
        output_resize_factor = int(float(str(app_state.selected_output_resize_factor.get())))
    except Exception:
        output_resize_factor = 0

    return upscale_factor, input_resize_factor, output_resize_factor

def update_file_widget(a, b, c) -> None:
    file_widget = None if app_state is None else app_state.file_widget
    if file_widget is None:
        return
        
    upscale_factor, input_resize_factor, output_resize_factor = get_values_for_file_widget()
    file_widget.set_upscale_factor(upscale_factor)
    file_widget.set_input_resize_factor(input_resize_factor)
    file_widget.set_output_resize_factor(output_resize_factor)

def get_current_ai_model() -> str:
    return app_state.preferences.ai_model

def get_current_ai_multithreading() -> int:
    if app_state.preferences.ai_multithreading == "OFF":
        return 1
    return int(app_state.preferences.ai_multithreading.split()[0])

def get_current_sharpening_amount() -> float:
    return {
        "OFF": 0,
        "Low": 0.3,
        "High": 0.5,
    }.get(app_state.preferences.sharpening, 0)

def show_error_message(exception: str) -> None:
    MessageBox(
        messageType   = "error",
        title         = "Upscale error",
        subtitle      = "Please report the error on Github or Telegram",
        default_value = None,
        option_list   = [f"\n {str(exception)} \n"]
    )

def get_upscale_factor() -> int:
    selected_AI_model = get_current_ai_model()
    if MENU_LIST_SEPARATOR[0] in selected_AI_model: return 0
    return get_model_upscale_factor(selected_AI_model)

# GUI widget factories ------------------

def place_option_background(row: float) -> None:
    background = App.create_option_background()
    background.place(relx = 0.75, rely = row, relwidth = 0.48, anchor = "center")

def apply_app_zoom(zoom: float) -> None:
    set_window_scaling(zoom)
    set_widget_scaling(zoom)

def open_files_action():
    def check_supported_selected_files(uploaded_file_list: list) -> list:
        return [file for file in uploaded_file_list if any(file.lower().endswith(ext.lower()) for ext in supported_file_extensions)]

    uploaded_files_list  = list(filedialog.askopenfilenames())
    supported_files_list = check_supported_selected_files(uploaded_files_list)

    if not supported_files_list:
        return

    upscale_factor, input_resize_factor, output_resize_factor = get_values_for_file_widget()

    if app_state.file_widget is not None and app_state.file_widget.winfo_exists():
        app_state.file_widget.add_files(supported_files_list)
        app_state.selected_file_list.extend(supported_files_list)
    else:
        app_state.selected_file_list = supported_files_list
        app_state.file_widget = FileWidget(
            master               = App.get_app_window(), 
            selected_file_list   = supported_files_list,
            upscale_factor       = upscale_factor,
            input_resize_factor  = input_resize_factor,
            output_resize_factor = output_resize_factor,
            fg_color             = background_color, 
            bg_color             = background_color
        )
        app_state.file_widget.place(relx = 0.0, rely = 0.0, relwidth = 0.5, relheight = 1.0)

def open_output_path_action():
    asked_selected_output_path = filedialog.askdirectory()
    if asked_selected_output_path == "":
        app_state.selected_output_path.set(OUTPUT_PATH_CODED)
        app_state.preferences.output_path = OUTPUT_PATH_CODED
    else:
        app_state.selected_output_path.set(asked_selected_output_path)
        app_state.preferences.output_path = asked_selected_output_path

    update_file_widget(1, 2, 3)

def apply_auto_vram_for_gpu(selected_gpu: str, fallback: Optional[str] = None) -> None:
    detected_vram = GPU.vram_for(selected_gpu)
    if   detected_vram is not None: value = str(detected_vram)
    elif fallback      is not None: value = fallback
    else:                           return

    app_state.selected_VRAM_limiter.set(value)
    app_state.preferences.vram_limiter = value

def apply_auto_codec_for_gpu(selected_gpu: str) -> None:
    codec = GPU.codec_for(selected_gpu)
    if codec is None or codec not in video_codec_list:
        return

    app_state.preferences.video_codec = codec
    if app_state.selected_video_codec is not None:
        app_state.selected_video_codec.set(codec)

def open_info_messagebox(title: str, subtitle: str, option_list: list) -> None:
    MessageBox(
        messageType   = "info",
        title         = title,
        subtitle      = subtitle,
        default_value = None,
        option_list   = option_list
    )


# App lifecycle ----------------------

def save_user_choices_in_json() -> None:
    app_state.preferences.output_path = app_state.selected_output_path.get()
    app_state.preferences.input_resize_factor = str(app_state.selected_input_resize_factor.get())
    app_state.preferences.output_resize_factor = str(app_state.selected_output_resize_factor.get())
    app_state.preferences.vram_limiter = str(app_state.selected_VRAM_limiter.get())

    user_preference = {
        "default_app_zoom":             app_state.preferences.app_zoom,
        "default_AI_model":             app_state.preferences.ai_model,
        "default_AI_multithreading":    app_state.preferences.ai_multithreading,
        "default_gpu":                  app_state.preferences.gpu,
        "default_keep_frames":          "ON" if app_state.preferences.keep_frames else "OFF",
        "default_image_extension":      app_state.preferences.image_extension,
        "default_video_extension":      app_state.preferences.video_extension,
        "default_video_codec":          app_state.preferences.video_codec,
        "default_sharpening":           app_state.preferences.sharpening,
        "default_output_path":          app_state.preferences.output_path,
        "default_input_resize_factor":  app_state.preferences.input_resize_factor,
        "default_output_resize_factor": app_state.preferences.output_resize_factor,
        "default_VRAM_limiter":         app_state.preferences.vram_limiter,
    }
    with open(USER_PREFERENCE_PATH, "w", encoding="utf-8") as preference_file:
        preference_file.write(json_dumps(user_preference))

def load_user_preferences() -> UserPreferences:
    if os_path_exists(USER_PREFERENCE_PATH):
        try:
            with open(USER_PREFERENCE_PATH, "r", encoding="utf-8") as json_file:
                json_data = json_load(json_file)
            print(f"[{app_name}] Preference file exist")
            return UserPreferences(
                app_zoom             = json_data.get("default_app_zoom",             "100%"),
                ai_model             = json_data.get("default_AI_model",             AI_models_list[0]),
                ai_multithreading    = json_data.get("default_AI_multithreading",    AI_multithreading_list[0]),
                gpu                  = json_data.get("default_gpu",                  gpus_list[0]),
                keep_frames          = json_data.get("default_keep_frames",          keep_frames_list[1]) == "ON",
                image_extension      = json_data.get("default_image_extension",      image_extension_list[0]),
                video_extension      = json_data.get("default_video_extension",      video_extension_list[0]),
                video_codec          = json_data.get("default_video_codec",          video_codec_list[0]),
                sharpening           = json_data.get("default_sharpening",           sharpening_list[1]),
                output_path          = json_data.get("default_output_path",          OUTPUT_PATH_CODED),
                input_resize_factor  = json_data.get("default_input_resize_factor",  str(50)),
                output_resize_factor = json_data.get("default_output_resize_factor", str(100)),
                vram_limiter         = json_data.get("default_VRAM_limiter",         str(4)),
            )
        except Exception as e:
            print(f"[{app_name}] Preference file is corrupted ({e}), using default coded value")

    return UserPreferences()

def on_app_close() -> None:
    save_user_choices_in_json()
    app_state.window.grab_release()
    app_state.window.destroy()
    write_process_status(app_state.process_status_q, f"{CLOSE_APP_STATUS}")
    stop_upscale_process()


class App():

    def __init__(self, window) -> None:
        self.toplevel_window = None
        window.protocol("WM_DELETE_WINDOW", on_app_close)

        window.title(get_AI_engine_info())
        window.geometry("1000x675")
        window.resizable(False, False)
        window.iconbitmap(find_by_relative_path("Assets" + os_separator + "logo.ico"))

        self.place_loadFile_section()
        self.place_app_name()
        self.place_app_zoom_and_links()
        self.place_AI_menu()
        self.place_AI_sharpening_menu()
        self.place_AI_multithreading_menu()
        self.place_input_output_resolution_textboxs()
        self.place_gpu_gpuVRAM_menus()
        self.place_image_video_output_menus()
        self.place_video_codec_keep_frames_menus()
        self.place_output_path_textbox()
        
        # Place action controls
        self.place_upscale_button()
        self.place_add_files_button()

    @staticmethod
    def place_at(widget, relx: float, rely: float) -> None:
        widget.place(relx = relx, rely = rely, anchor = "center")

    @staticmethod
    def place_loadFile_section() -> None:
        background = App.create_panel_background()

        text_drop = (" SUPPORTED FILES \n\n "
                   + "IMAGES - jpg png tif bmp webp heic \n " 
                   + "VIDEOS - mp4 webm mkv flv gif avi mov mpg qt 3gp ")

        input_file_text = CTkLabel(
            master     = App.get_app_window(), 
            text       = text_drop,
            fg_color   = background_color,
            bg_color   = background_color,
            text_color = CARD_MUTED_COLOR,
            width      = 300,
            height     = 150,
            font       = bold13,
            anchor     = "center"
        )
    
        input_file_button = CTkButton(
            master       = App.get_app_window(),
            command      = open_files_action, 
            text         = "SELECT FILES",
            width        = 140,
            height       = 30,
            font         = bold12,
            border_width  = 2,
            corner_radius = UI_CORNER_RADIUS,
            fg_color      = "#282828",
            text_color    = "#E0E0E0",
            border_color  = UI_ACCENT_COLOR
        )
    
        background.place(relx = 0.0, rely = 0.0, relwidth = 0.5, relheight = 1.0)
        App.place_at(input_file_text, 0.25, 0.4)
        App.place_at(input_file_button, 0.25, 0.5)

    @staticmethod
    def place_app_name() -> None:
        background = App.create_panel_background()
        app_name_label = CTkLabel(
            master     = App.get_app_window(), 
            text       = app_name + " " + version,
            fg_color   = background_color,
            bg_color   = background_color,
            text_color = app_name_color,
            font       = bold18,
            anchor     = "w"
        )
        background.place(relx = 0.5, rely = 0.0, relwidth = 0.5, relheight = 1.0)
        App.place_at(app_name_label, COL_TITLE - 0.055, ROW_HEADER)

    @staticmethod
    def place_app_zoom_and_links() -> None:
        label_app_zoom = CTkLabel(
            master     = App.get_app_window(),
            text       = "App zoom",
            width      = 50,
            height     = 22,
            fg_color   = "transparent",
            bg_color   = background_color,
            text_color = CARD_TITLE_COLOR,
            font       = bold13,
            anchor     = "w"
        )
        zoom_option_menu = App.create_option_menu(
            command       = App.select_app_zoom, 
            values        = zoom_option_list, 
            default_value = app_state.preferences.app_zoom, 
            width         = 71
        )
        App.place_at(label_app_zoom, COL_ZOOM-0.06, ROW_HEADER)
        App.place_at(zoom_option_menu, COL_ZOOM+0.0155, ROW_HEADER)

        def opentelegram() -> None: open_browser(telegramme, new=1)
        def opengithub()   -> None: open_browser(githubme, new=1)

        telegram_button = App.create_link_button(command = opentelegram, icon = logo_telegram)
        App.place_at(telegram_button, COL_ZOOM+0.075, ROW_HEADER)

        git_button = App.create_link_button(command = opengithub, icon = logo_git)
        App.place_at(git_button, COL_ZOOM+0.11, ROW_HEADER)

    @staticmethod
    def place_AI_menu() -> None:
        def open_info_AI_model():
            option_list = [
                "\n"
                "LVAx2"
                "\n"
                " - Target: Live-action video upscaling"
                "\n"
                " - Tips: AI sharpening - OFF/Low"
                "\n",

                "\n"
                "RealESR_Gx4 - RealESR_Ax4"
                "\n"
                " - Target: Animated/degraded live-action video upscaling"
                "\n"
                " - Tips: AI sharpening - Low for animation, High for live-action videos"
                "\n",

                "\n"
                "BSRGANx2 - BSRGANx4"
                "\n"
                " - Target: High-quality image upscaling"
                "\n"
                " - Tips: can be used to upscale videos but will be slow"
                "\n",

                "\n"
                "RealESRGANx4"
                "\n"
                " - Target: High-quality image upscaling"
                "\n"
                " - Tips: can be used to upscale videos but will be slow"
                "\n",

                "\n"
                "MSharpx4"
                "\n"
                " - Target: Image upscaling and sharpening"
                "\n"
                " - Tips: to use on good quality photos (not too much noise)"
                "\n",

                "\n"
                "IRCNN_Mx1 - IRCNN_Lx1"
                "\n"
                " - Target: Video/image denoising"
                "\n"
                " - Tips: AI sharpening - OFF"
                "\n",

                "\n"
                "NomosWebPhoto_RealPLKSRx4"
                "\n"
                " - Target: Fast, natural photorealistic image upscaling"
                "\n"
                " - Tips: Great for web photos; avoids harsh edge artifacts and halos"
                "\n",

                "\n"
                "SwinIRLargex4"
                "\n"
                " - Target: Ultra high-fidelity image & artwork upscaling"
                "\n"
                " - Tips: Preserves fine texture and line art without artifacts; slower processing time"
                "\n",
            ]
            open_info_messagebox("AI model", "Select the AI model based on your content type", option_list)

        row = ROW_AI_MODEL
        place_option_background(row)

        info_button = App.create_info_button(open_info_AI_model, "AI model")
        option_menu = App.create_option_menu(App.select_AI_from_menu, AI_models_list, app_state.preferences.ai_model)

        App.place_at(info_button, COL_INFO_L, row)
        App.place_at(option_menu, COL_MENU_C, row)

    @staticmethod
    def place_AI_sharpening_menu() -> None:
        def open_info_AI_sharpening():
            option_list = [
                " Sharpening applies an unsharp mask to the AI result to bring back perceived detail",
                " \n SHARPENING OPTIONS\n" +
                "  - [OFF] No sharpening is applied\n" +
                "  - [Low] Light sharpening\n" +
                "  - [High] Stronger sharpening\n",
                " \n NOTES\n" +
                "  - Useful when the AI output looks too soft or smooth\n" +
                "  - Works only on the AI output, so it can't reintroduce source noise/compression artifacts\n",
            ]
            open_info_messagebox("AI sharpening", "Sharpen the AI output to fine-tune detail", option_list)

        row = ROW_AI_SHARPENING
        place_option_background(row)

        info_button = App.create_info_button(open_info_AI_sharpening, "AI sharpening")
        option_menu = App.create_option_menu(App.select_sharpening_from_menu, sharpening_list, app_state.preferences.sharpening)

        App.place_at(info_button, COL_INFO_L, row)
        App.place_at(option_menu, COL_MENU_C, row)

    @staticmethod
    def place_AI_multithreading_menu() -> None:
        def open_info_AI_multithreading():
            option_list = [
                " This option can enhance video upscaling performance, especially on powerful GPUs.",
                " \n AI MULTITHREADING OPTIONS\n"
                + "  - OFF - Processes one frame at a time.\n"
                + "  - 2 threads - Processes two frames simultaneously.\n"
                + "  - 4 threads - Processes four frames simultaneously.\n"
                + "  - 6 threads - Processes six frames simultaneously.\n"
                + "  - 8 threads - Processes eight frames simultaneously.\n",
                " \n NOTES\n"
                + "  - Higher thread counts increase CPU, GPU, and RAM usage.\n"
                + "  - The GPU may be heavily stressed, potentially reaching high temperatures.\n"
                + "  - Monitor your system's temperature to prevent overheating.\n"
                + "  - If the chosen thread count exceeds GPU capacity, the app automatically selects an optimal value.\n",
            ]
            open_info_messagebox("AI multithreading", "Process multiple video frames in parallel to speed up upscaling", option_list)

        row = ROW_AI_MULTITHREADING
        place_option_background(row)

        info_button = App.create_info_button(open_info_AI_multithreading, "AI multithreading")
        option_menu = App.create_option_menu(App.select_AI_multithreading_from_menu, AI_multithreading_list, app_state.preferences.ai_multithreading)

        App.place_at(info_button, COL_INFO_L, row)
        App.place_at(option_menu, COL_MENU_C, row)

    @staticmethod
    def place_input_output_resolution_textboxs() -> None:
        def open_info_input_resolution():
            option_list = [
                " A high value (>50%) will create high quality photos/videos but will be slower",
                " While a low value (<50%) will create good quality photos/videos but will much faster",
                " \n For example, for a 1080p (1920x1080) image/video\n" + 
                " - Input scale 25% => input to AI 270p (480x270)\n" +
                " - Input scale 50% => input to AI 540p (960x540)\n" + 
                " - Input scale 75% => input to AI 810p (1440x810)\n" + 
                " - Input scale 100% => input to AI 1080p (1920x1080) \n",
            ]
            open_info_messagebox("Input resolution %", "Controls the resolution fed to the AI — lower is faster, higher is sharper", option_list)

        def open_info_output_resolution():
            option_list = [
                " 100% keeps the exact resolution produced by the AI upscaling",
                " A lower value (<100%) will downscale the AI result to a smaller resolution, saving space and processing time",
                " A higher value (>100%) will further upscale the AI output, increasing size but not adding real details",
                "\n For example, if the AI generates a 4K (3840x2160) image/video\n" +
                " - Output scale 50%  => final output 1920x1080 (downscaled)\n" +
                " - Output scale 100% => final output 3840x2160 (AI native)\n" +
                " - Output scale 200% => final output 7680x4320 (8K, interpolated)\n",
            ]
            open_info_messagebox("Output resolution %", "Controls the final output resolution after AI upscaling", option_list)

        row = ROW_RESOLUTION
        place_option_background(row)

        info_button = App.create_info_button(open_info_input_resolution, "Input scale %")
        option_menu = App.create_text_box(App.get_input_resize_factor_var(), width = little_textbox_width) 
        App.place_at(info_button, COL_INFO_L, row)
        App.place_at(option_menu, COL_TEXT_L, row)

        info_button = App.create_info_button(open_info_output_resolution, "Output scale %")
        option_menu = App.create_text_box(App.get_output_resize_factor_var(), width = little_textbox_width)  
        App.place_at(info_button, COL_INFO_R, row)
        App.place_at(option_menu, COL_TEXT_R, row)

    @staticmethod
    def place_gpu_gpuVRAM_menus() -> None:
        def open_info_gpu():
            option_list = [
                "\n The app automatically detects the GPUs installed on your system\n" +
                "  - Each entry is a GPU detected on your PC, listed by name\n" +
                "  - If no GPU is detected the menu shows \"No GPU found\"\n",
                "\n NOTES\n" +
                "  - Keep in mind that the more powerful the chosen GPU is, the faster the upscaling will be\n" +
                "  - For optimal performance, it is essential to regularly update your GPU drivers\n" +
                "  - If no GPU is detected the app may fall back to the CPU\n"
            ]
            open_info_messagebox("GPU", "Select which GPU to use for AI inference", option_list)

        def open_info_vram_limiter():
            option_list = [
                " This value is auto-detected from the selected GPU's dedicated VRAM at startup",
                " You can still override it manually if the detected value is not correct",
                " Make sure to enter the correct value based on the selected GPU's VRAM",
                " Setting a value higher than the available VRAM may cause upscale failure",
                " For Intel integrated GPUs (UHD / Iris Xe) or AMD integrated GPUs (Vega 3/5/7), select 2 GB to avoid issues",
            ]
            open_info_messagebox("GPU VRAM (GB)", "Match this value to your GPU's available VRAM to avoid out-of-memory errors", option_list)

        row = ROW_GPU
        place_option_background(row)

        gpu_menu_list = GPU.menu_list()
        if app_state.preferences.gpu not in gpu_menu_list:
            app_state.preferences.gpu = GPU.default()

        info_button = App.create_info_button(open_info_gpu, "GPU")
        option_menu = App.create_option_menu(App.select_gpu_from_menu, gpu_menu_list, app_state.preferences.gpu, width = little_menu_width) 
        App.place_at(info_button, COL_INFO_L, row)
        App.place_at(option_menu, COL_MENU_L, row)

        info_button = App.create_info_button(open_info_vram_limiter, "GPU VRAM (GB)")
        option_menu = App.create_text_box(App.get_vram_limiter_var(), width = little_textbox_width)  
        App.place_at(info_button, COL_INFO_R, row)
        App.place_at(option_menu, COL_TEXT_R, row)

    @staticmethod
    def place_image_video_output_menus() -> None:
        def open_info_image_output():
            option_list = [
                " \n PNG\n - Very good quality\n - Slow and heavy file\n - Supports transparent images\n - Lossless compression\n",
                " \n JPG\n - Good quality\n - Fast and lightweight file\n - Lossy compression\n",
                " \n BMP\n - Highest quality\n - Slow and heavy file\n - Uncompressed format\n",
                " \n TIFF\n - Highest quality\n - Very slow and heavy file\n - Supports multiple layers and transparency\n",
            ]
            open_info_messagebox("Image output", "Choose the output format for upscaled images", option_list)

        def open_info_video_extension():
            option_list = [
                " \n MP4\n - Most widely supported format\n - Good quality with efficient compression\n",
                " \n MKV\n - High-quality format with multiple tracks support\n",
                " \n AVI\n - Older format with high compatibility\n",
                " \n MOV\n - High-quality format developed by Apple\n",
            ]
            open_info_messagebox("Video output", "Choose the container format for upscaled videos", option_list)

        row = ROW_OUTPUT_FORMAT
        place_option_background(row)

        info_button = App.create_info_button(open_info_image_output, "Image ext.")
        option_menu = App.create_option_menu(App.select_image_extension_from_menu, image_extension_list, app_state.preferences.image_extension, width = little_menu_width)
        App.place_at(info_button, COL_INFO_L, row)
        App.place_at(option_menu, COL_MENU_L, row)

        info_button = App.create_info_button(open_info_video_extension, "Video ext.")
        option_menu = App.create_option_menu(App.select_video_extension_from_menu, video_extension_list, app_state.preferences.video_extension, width = little_menu_width)
        App.place_at(info_button, COL_INFO_R, row)
        App.place_at(option_menu, COL_MENU_R, row)

    @staticmethod
    def place_video_codec_keep_frames_menus() -> None:
        def open_info_video_codec():
            option_list = [
                " \n SOFTWARE ENCODING (CPU)\n - x264 | H.264 software encoding\n - x265 | HEVC (H.265) software encoding\n",
                " \n NVIDIA GPU ENCODING (NVENC)\n - h264_nvenc | H.264\n - hevc_nvenc | HEVC\n",
                " \n AMD GPU ENCODING (AMF)\n - h264_amf | H.264\n - hevc_amf | HEVC\n",
                " \n INTEL GPU ENCODING (QSV)\n - h264_qsv | H.264\n - hevc_qsv | HEVC\n"
            ]
            open_info_messagebox("Video codec", "Choose the encoder used to compress the upscaled video", option_list)

        def open_info_keep_frames():
            option_list = [
                "\n ON \n The app does NOT delete the video frames after creating the upscaled video \n",
                "\n OFF \n The app deletes the video frames after creating the upscaled video \n"
            ]
            open_info_messagebox("Keep frames", "Choose whether to keep the extracted frames folder after encoding", option_list)

        row = ROW_CODEC
        place_option_background(row)

        info_button = App.create_info_button(open_info_video_codec, "Video codec")
        option_menu = App.create_option_menu(App.select_video_codec_from_menu, video_codec_list, app_state.preferences.video_codec, width = little_menu_width, variable = App.get_video_codec_var())
        App.place_at(info_button, COL_INFO_L, row)
        App.place_at(option_menu, COL_MENU_L, row)

        info_button = App.create_info_button(open_info_keep_frames, "Keep frames")
        option_menu = App.create_option_menu(App.select_save_frame_from_menu, keep_frames_list, "ON" if app_state.preferences.keep_frames else "OFF", width = little_menu_width)
        App.place_at(info_button, COL_INFO_R, row)
        App.place_at(option_menu, COL_MENU_R, row)

    @staticmethod
    def place_output_path_textbox() -> None:
        def open_info_output_path():
            option_list = [
                "\n The default path is defined by the input files.",
                " Otherwise it is possible to select the desired path using the SELECT button",
            ]
            open_info_messagebox("Output path", "Choose where upscaled files are saved", option_list)

        background    = App.create_option_background()
        info_button   = App.create_info_button(open_info_output_path, "Output path")
        option_menu   = App.create_text_box(App.get_output_path_var(), width = 250, state = DISABLED) 
        active_button = App.create_active_button(
            command = open_output_path_action, 
            text    = "SELECT", 
            icon    = None, 
            width   = 60, 
            height  = 26
        )
  
        background.place(relx = 0.75, rely = ROW_OUTPUT_PATH, relwidth = 0.48, anchor = "center")
        App.place_at(info_button, COL_INFO_L, ROW_OUTPUT_PATH)
        App.place_at(active_button, COL_INFO_L + 0.052, ROW_OUTPUT_PATH)
        App.place_at(option_menu, COL_ZOOM - 0.008, ROW_OUTPUT_PATH)

    @staticmethod
    def place_stop_button() -> None: 
        stop_button = App.create_active_button(
            command      = stop_button_command,
            text         = "STOP",
            icon         = stop_icon,
            width        = 130,
            height       = 30,
            border_color = "#EC1D1D"
        )
        App.place_at(stop_button, 0.63, ROW_ACTIONS)

    @staticmethod
    def place_upscale_button() -> None: 
        upscale_button = App.create_active_button(
            command = upscale_button_command,
            text    = "UPSCALE",
            icon    = upscale_icon,
            width   = 130,
            height  = 30
        )
        App.place_at(upscale_button, 0.63, ROW_ACTIONS)

    @staticmethod
    def place_add_files_button() -> None:
        add_button = App.create_active_button(
            command = open_files_action,
            text    = "ADD FILES",
            icon    = None,
            width   = 130,
            height  = 30,
            border_color = UI_ACCENT_COLOR
        )
        App.place_at(add_button, 0.83, ROW_ACTIONS)

    @staticmethod
    def select_app_zoom(selected_option: str) -> None:
        app_state.preferences.app_zoom = selected_option
        apply_app_zoom(float(selected_option.replace("%", "")) / 100)

    @staticmethod
    def select_AI_from_menu(selected_option: str) -> None:
        app_state.preferences.ai_model = selected_option
        update_file_widget(1, 2, 3)

    @staticmethod
    def select_AI_multithreading_from_menu(selected_option: str) -> None:
        app_state.preferences.ai_multithreading = selected_option

    @staticmethod
    def select_sharpening_from_menu(selected_option: str) -> None:
        app_state.preferences.sharpening = selected_option
        update_file_widget(1, 2, 3)

    @staticmethod
    def select_gpu_from_menu(selected_option: str) -> None:
        app_state.preferences.gpu = selected_option
        apply_auto_vram_for_gpu(selected_option)
        apply_auto_codec_for_gpu(selected_option)

    @staticmethod
    def select_save_frame_from_menu(selected_option: str):
        app_state.preferences.keep_frames = selected_option == "ON"

    @staticmethod
    def select_image_extension_from_menu(selected_option: str) -> None:
        app_state.preferences.image_extension = selected_option

    @staticmethod
    def select_video_extension_from_menu(selected_option: str) -> None:
        app_state.preferences.video_extension = selected_option

    @staticmethod
    def select_video_codec_from_menu(selected_option: str) -> None:
        app_state.preferences.video_codec = selected_option

    @staticmethod
    def create_option_background() -> CTkFrame:
        return CTkFrame(
            master   = App.get_app_window(),
            bg_color = background_color,
            fg_color = CARD_BACKGROUND_COLOR,
            height   = 46,
            corner_radius = 12,
            border_width  = 1,
            border_color  = CARD_BORDER_COLOR
        )

    @staticmethod
    def create_panel_background() -> CTkFrame:
        return CTkFrame(
            master        = App.get_app_window(),
            fg_color      = background_color,
            corner_radius = 0,
            border_width  = 0
        )

    @staticmethod
    def create_info_button(command: Callable, text: str, width: int = 200) -> CTkFrame:
        frame = CTkFrame(
            master   = App.get_app_window(), 
            fg_color = CARD_BACKGROUND_COLOR, 
            height   = 25
        )
        button = CTkButton(
            master        = frame,
            command       = command,
            font          = bold14,
            text          = "?",
            border_width  = 0,
            fg_color      = CARD_BACKGROUND_COLOR,
            hover_color   = CARD_BACKGROUND_COLOR,
            text_color    = CARD_MUTED_COLOR,
            width         = 20,
            height        = 20,
            corner_radius = UI_CORNER_RADIUS
        )
        button.bind("<Enter>", lambda e: button.configure(text_color = UI_ACCENT_COLOR))
        button.bind("<Leave>", lambda e: button.configure(text_color = CARD_MUTED_COLOR))
        button.grid(row=0, column=0, padx=(0, 7), pady=0, sticky="w")

        label = CTkLabel(
            master     = frame,
            text       = text,
            width      = width,
            height     = 22,
            fg_color   = "transparent",
            bg_color   = CARD_BACKGROUND_COLOR,
            text_color = CARD_VALUE_COLOR,
            font       = bold13,
            anchor     = "w"
        )
        label.grid(row=0, column=1, pady=0, sticky="w")

        frame.grid_propagate(False)
        frame.grid_rowconfigure(0, weight=1)
        frame.grid_columnconfigure(1, weight=1)
        return frame

    @staticmethod
    def create_option_menu(
            command:       Callable, 
            values:        list,
            default_value: str,
            border_color:  str = UI_BORDER_COLOR, 
            border_width:  int = 1,
            width:         int = 159,
            height:        int = 26,
            variable:      Optional[StringVar] = None
        ) -> CTkFrame:

        total_width  = (width + 2 * border_width)
        total_height = (height + 2 * border_width)

        frame = CTkFrame(
            master        = App.get_app_window(),
            fg_color      = background_color,
            width         = total_width,
            height        = total_height,
            border_width  = 0,
            corner_radius = UI_CORNER_RADIUS,
        )

        option_menu = CTkOptionMenu(
            master             = frame, 
            command            = command,
            values             = values,
            variable           = variable,
            width              = width,
            height             = height,
            corner_radius      = UI_CORNER_RADIUS,
            dropdown_font      = bold12,
            font               = bold11,
            anchor             = "center",
            text_color         = text_color,
            fg_color           = background_color,
            button_color       = background_color,
            button_hover_color = background_color,
            dropdown_fg_color  = background_color
        )

        option_menu.place(x = (total_width - width) / 2, y = (total_height - height) / 2)
        option_menu.set(default_value)
        return frame

    @staticmethod
    def create_text_box(
            textvariable: StringVar, 
            width:        int,
            height:       int = 26,
            state:        str = "normal"
        ) -> CTkEntry:

        return CTkEntry(
            master        = App.get_app_window(), 
            textvariable  = textvariable,
            corner_radius = UI_CORNER_RADIUS,
            width         = width,
            height        = height,
            font          = bold11,
            justify       = "center",
            text_color    = text_color,
            fg_color      = "#000000",
            border_width  = 2,
            border_color  = UI_BORDER_COLOR,
            state         = state,
        )

    @staticmethod
    def create_active_button(
            command:      Callable,
            text:         str,
            icon:         Optional[CTkImage],
            width:        int = 140,
            height:       int = 30,
            border_color: str = UI_ACCENT_COLOR
        ) -> CTkButton:

        button = CTkButton(
            master        = App.get_app_window(), 
            text          = text,
            image         = icon,
            width         = width,
            height        = height,
            font          = bold11,
            border_width  = 2,
            corner_radius = UI_CORNER_RADIUS,
            fg_color      = "#282828",
            text_color    = "#E0E0E0",
            border_color  = border_color
        )

        def _press_feedback() -> None:
            if button.winfo_exists():
                button.configure(fg_color = "#1E1E1E")
                button.after(120, lambda: button.winfo_exists() and button.configure(fg_color = "#282828"))
            command()

        button.configure(command = _press_feedback)
        return button

    @staticmethod
    def create_link_button(command: Callable, icon: CTkImage) -> CTkButton:
        button = CTkButton(
            master        = App.get_app_window(),
            command       = command,
            image         = icon,
            width         = 30,
            height        = 30,
            border_width  = 2,
            corner_radius = UI_CORNER_RADIUS,
            bg_color      = background_color,
            fg_color      = CARD_BACKGROUND_COLOR,
            hover_color   = widget_background_color,
            text_color    = text_color,
            border_color  = CARD_BORDER_COLOR,
            anchor        = "center",
            text          = "", 
            font          = bold11
        )
        button.bind("<Enter>", lambda e: button.configure(border_color = UI_ACCENT_COLOR))
        button.bind("<Leave>", lambda e: button.configure(border_color = CARD_BORDER_COLOR))
        return button

    @staticmethod
    def get_app_window() -> CTk:
        return app_state.window

    @staticmethod
    def get_info_message_var() -> StringVar:
        return app_state.info_message

    @staticmethod
    def get_output_path_var() -> StringVar:
        return app_state.selected_output_path

    @staticmethod
    def get_input_resize_factor_var() -> StringVar:
        return app_state.selected_input_resize_factor

    @staticmethod
    def get_output_resize_factor_var() -> StringVar:
        return app_state.selected_output_resize_factor

    @staticmethod
    def get_vram_limiter_var() -> StringVar:
        return app_state.selected_VRAM_limiter

    @staticmethod
    def get_video_codec_var() -> StringVar:
        return app_state.selected_video_codec


# Main entry point ---------------------

if __name__ == "__main__":
    multiprocessing_freeze_support()

    preferences = load_user_preferences()
    app_state = AppState(preferences = preferences)

    set_appearance_mode("Dark")
    set_default_color_theme("dark-blue")
    apply_app_zoom(float(preferences.app_zoom.replace("%", "")) / 100)

    free_ram_gb = psutil_virtual_memory().available / (1024**3)
    if   free_ram_gb < 8:  queue_maxsize = 30
    elif free_ram_gb < 16: queue_maxsize = 50
    elif free_ram_gb < 32: queue_maxsize = 100
    elif free_ram_gb < 64: queue_maxsize = 150
    else:                  queue_maxsize = 200
    print(f"[{app_name}] free RAM: {free_ram_gb:.2f} GB - queue_maxsize = {queue_maxsize}")
    
    multiprocessing_manager    = multiprocessing_Manager()
    process_status_q           = multiprocessing_manager.Queue(maxsize=1)
    video_frames_and_info_q    = multiprocessing_manager.Queue(maxsize=queue_maxsize)
    event_stop_upscale_process = multiprocessing_manager.Event()

    app_state.window                        = CTk()
    app_state.info_message                  = StringVar()
    app_state.selected_output_path          = StringVar()
    app_state.selected_input_resize_factor  = StringVar()
    app_state.selected_output_resize_factor = StringVar()
    app_state.selected_VRAM_limiter         = StringVar()
    app_state.selected_video_codec          = StringVar()
    app_state.process_status_q              = process_status_q
    app_state.video_frames_and_info_q       = video_frames_and_info_q
    app_state.event_stop_upscale_process    = event_stop_upscale_process

    GPU.detect()
    if GPU.detected:
        print(f"[{app_name}] Detected GPUs:")
        for gpu in GPU.detected:
            print(f"    - GPU {gpu.device_id + 1}: {gpu.name} ({gpu.vram_gb} GB VRAM)")
    else:
        print(f"[{app_name}] GPU detection unavailable, using saved value")

    if preferences.gpu not in GPU.menu_list(): preferences.gpu = GPU.default()

    app_state.selected_input_resize_factor.set(preferences.input_resize_factor)
    app_state.selected_output_resize_factor.set(preferences.output_resize_factor)
    apply_auto_vram_for_gpu(preferences.gpu, fallback = preferences.vram_limiter)
    apply_auto_codec_for_gpu(preferences.gpu)
    app_state.selected_video_codec.set(preferences.video_codec)
    app_state.selected_output_path.set(preferences.output_path)
    app_state.selected_file_list = []

    app_state.queue_engine = AsyncQueueEngine(app_state.window, app_state.info_message)

    app_state.info_message.set("Hi :)")
    app_state.selected_input_resize_factor.trace_add('write', update_file_widget)
    app_state.selected_output_resize_factor.trace_add('write', update_file_widget)

    font   = "Segoe UI"    
    bold8  = CTkFont(family = font, size = 8, weight = "bold")
    bold9  = CTkFont(family = font, size = 9, weight = "bold")
    bold10 = CTkFont(family = font, size = 10, weight = "bold")
    bold11 = CTkFont(family = font, size = 11, weight = "bold")
    bold12 = CTkFont(family = font, size = 12, weight = "bold")
    bold13 = CTkFont(family = font, size = 13, weight = "bold")
    bold14 = CTkFont(family = font, size = 14, weight = "bold")
    bold16 = CTkFont(family = font, size = 16, weight = "bold")
    bold17 = CTkFont(family = font, size = 17, weight = "bold")
    bold18 = CTkFont(family = font, size = 18, weight = "bold")
    bold19 = CTkFont(family = font, size = 19, weight = "bold")
    bold20 = CTkFont(family = font, size = 20, weight = "bold")
    bold21 = CTkFont(family = font, size = 21, weight = "bold")
    bold22 = CTkFont(family = font, size = 22, weight = "bold")
    bold23 = CTkFont(family = font, size = 23, weight = "bold")
    bold24 = CTkFont(family = font, size = 24, weight = "bold")

    # Images
    logo_git      = CTkImage(pillow_image_open(find_by_relative_path(f"Assets{os_separator}github_logo.png")),    size=(18, 18))
    logo_telegram = CTkImage(pillow_image_open(find_by_relative_path(f"Assets{os_separator}telegram_logo.png")),  size=(16, 16))
    stop_icon     = CTkImage(pillow_image_open(find_by_relative_path(f"Assets{os_separator}stop_icon.png")),      size=(15, 15))
    upscale_icon  = CTkImage(pillow_image_open(find_by_relative_path(f"Assets{os_separator}upscale_icon.png")),   size=(15, 15))
    clear_icon    = CTkImage(pillow_image_open(find_by_relative_path(f"Assets{os_separator}clear_icon.png")),     size=(15, 15))
    info_icon     = CTkImage(pillow_image_open(find_by_relative_path(f"Assets{os_separator}info_icon.png")),      size=(18, 18))

    app = App(app_state.window)
    app_state.window.update()
    app_state.window.mainloop()