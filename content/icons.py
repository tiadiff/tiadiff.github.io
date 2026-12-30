"""Small stroke icons for the catalog, drawn in a 24 by 24 view box."""

PATHS = {
    "download": "M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5",
    "arrow": "M4 12h16m-6-6 6 6-6 6",
    "back": "M20 12H4m6-6-6 6 6 6",
    "outside": "M5 19 19 5M6 5h13v13",
    "star": "M12 2 15 8.5l7 .9-5.2 5 .9 7.1L12 18l-5.7 3.5.9-7.1-5.2-5 7-.9Z",
    "search": "M17 10.5a6.5 6.5 0 1 1-13 0 6.5 6.5 0 1 1 13 0Zm-2 4.8 5.4 5.3",
    "play": "M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0ZM10 8l6 4-6 4Z",
    "stream": "M3 15V4h18v16H10M3 20h.1M3 17q3 0 3 3M3 13q7 0 7 7M3 9q11 0 11 11",
    "cube": "M12 2 3 7v10l9 5 9-5V7ZM3 7l9 5 9-5m-9 5v10M7.5 4.5l9 5",
    "amp": "M3 10v4m4-8v12m5-15v18m5-13v8m4-6v4",
    "frames": "M7 4h14v12H7zM3 8v12h14M12 8l4 2-4 2Z",
    "document": "M5 3h9l5 5v13H5ZM14 3v6h5M9 13h6m-6 4h5",
    "game": "M9 17h6l3 3q4 2 3-5l-1-6q-1-4-4-4H8q-3 0-4 4l-1 6q-1 7 3 5ZM6 11h4m-2-2v4m7-1h.2m2-2h.2",
    "printer": "M6 9V3h12v6M6 17H3V9h18v8h-3M6 14h12v7H6zm11-2h1",
    "sliders": "M5 3v4m0 4v10M3 7h4v4H3zM12 3v10m0 4v4m-2-8h4v4h-4zM19 3v6m0 4v8M17 9h4v4h-4z",
    "cut": "M9 6a3 3 0 1 1-6 0 3 3 0 1 1 6 0ZM9 18a3 3 0 1 1-6 0 3 3 0 1 1 6 0ZM8 8l12 12M8 16 20 4",
    "calculator": "M5 3h14v18H5ZM8 7h8m-8 4h.1m3.9 0h.1m3.9 0h.1M8 15h.1m3.9 0h.1m3.9 0v3M8 18h.1m3.9 0h.1",
    "copy": "M8 8h12v13H8ZM4 16H3V3h12v1",
    "caption": "M3 5h18v14H3Zm7 5a2.5 2.5 0 1 0 0 4m7-4a2.5 2.5 0 1 0 0 4",
    "pen": "M3 21l2-6L17 3l4 4L9 19Zm2-6 4 4m5-13 4 4M13 21h8",
    "eye": "M2 12Q12-3 22 12 12 27 2 12ZM15 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0Z",
    "note": "M9 17V5l11-2v12M9 9l11-2M9 17a3 3 0 1 1-6 0 3 3 0 1 1 6 0Zm11-2a3 3 0 1 1-6 0 3 3 0 1 1 6 0Z",
    "widget": "M3 4h18v16H3ZM3 9h18m-6-3h.2m2.8 0h.2M7 13h6m-6 3h9",
    "list": "M4 6h.5M4 12h.5M4 18h.5M9 6h11M9 12h11M9 18h11",
    "plug": "M8 3v5m8-5v5m-11 0h14v3a7 7 0 0 1-14 0ZM12 18v4",
    "sound": "M3 9h4l5-5v16l-5-5H3Zm13 0q3 3 0 6m3-9q6 6 0 12",
}


def icon(name):
    return (
        '<svg class="icon" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" '
        'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
        f'<path d="{PATHS[name]}"/></svg>'
    )
