const paths = {
  arrow:'M3 12h18m-7-7 7 7-7 7',
  down:'m6 9 6 6 6-6',
  left:'M21 12H3m7 7-7-7 7-7',
  menu:'M2 7h20M2 16h15',
  close:'m5 5 14 14m0-14L5 19',
  bag:'M4 7h16l1 14H3L4 7Zm4 2V6a4 4 0 0 1 8 0v3',
  heart:'M12 21 3.8 13C-2 7.2 5.3-1 12 6c6.7-7 14 1.2 8.2 7Z',
  truck:'M2 17V5h13v12H9m6-9h4l3 5v4h-1M2 17h2m11 0h1M5 17a2 2 0 1 0 4 0 2 2 0 1 0-4 0m11 0a2 2 0 1 0 4 0 2 2 0 1 0-4 0',
  guarantee:'M12 2c-4 3-7 3-9 3 0 9 2 13 9 17 7-4 9-8 9-17-2 0-5 0-9-3Zm-4 9 3 3 5-5',
  exchange:'M3 8a10 10 0 0 1 17-2l1 2m0-5v5h-5m5 8a10 10 0 0 1-17 2l-1-2m0 5v-5h5',
  ruler:'M2 16 16 2l6 6L8 22Zm5-5 3 3m0-6 2 2m1-5 3 3m-12 6 2 2',
  waist:'M6 2c0 5 5 8 0 15l-1 5M18 2c0 5-5 8 0 15l1 5M1 10h5L3 7m3 3-3 3m20-3h-5l3-3m-3 3 3 3',
  lift:'M6 3c0 5-4 6-4 11 0 8 10 8 10 1 0 7 10 7 10-1 0-5-4-6-4-11M8 11l4-5 4 5m-4-5v8',
  smooth:'M3 9c5-7 13 7 18 0M3 14c5-7 13 7 18 0M3 19c5-7 13 7 18 0',
  feather:'M3 21 16 8m-9 9v-6l7-7a4.5 4.5 0 0 1 6 6l-3 3h-4m2 2-2 2H7',
  air:'M2 9h12a3 3 0 1 0-3-3M1 13h18a3 3 0 1 0-3-3M4 17h8a2.5 2.5 0 1 1-2 2',
  edges:'M3 5c6 2 12 2 18 0v5c-6 2-12 2-18 0Zm1 10v6m-2-2 2 2 2-2m6-4v6m-2-2 2 2 2-2m6-4v6m-2-2 2 2 2-2',
  play:'M8 5v14l11-7z',
  check:'m4 12 5 5L20 6',
  expand:'M9 3H3v6m12-6h6v6M3 15v6h6m6 0h6v-6'
};
export const icon = key => `<svg aria-hidden="true" focusable="false" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="${paths[key]}"/></svg>`;
