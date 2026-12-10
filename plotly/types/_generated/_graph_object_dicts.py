#                   --- THIS FILE IS AUTO-GENERATED ---
# Modifications will be overwitten the next time code generation run.

from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from typing_extensions import TypeAlias, TypedDict

if TYPE_CHECKING:
    from collections.abc import Sequence
    from typing import Any, SupportsFloat

    from plotly import graph_objs as _go

    from .._common import ArrayLike, Color, Colorscale, Datum, ImageLike
    from ._vocabulary import Trace

__all__ = [
    "TraceDict",
    "FigureDict",
    "BarDict",
    "BarErrorXDict",
    "BarErrorYDict",
    "BarHoverlabelDict",
    "BarHoverlabelFontDict",
    "BarInsidetextfontDict",
    "BarLegendgrouptitleDict",
    "BarLegendgrouptitleFontDict",
    "BarMarkerColorBarDict",
    "BarMarkerColorBarTickfontDict",
    "BarMarkerColorBarTickformatstopDict",
    "BarMarkerColorBarTitleDict",
    "BarMarkerColorBarTitleFontDict",
    "BarMarkerDict",
    "BarMarkerLineDict",
    "BarMarkerPatternDict",
    "BarOutsidetextfontDict",
    "BarSelectedDict",
    "BarSelectedMarkerDict",
    "BarSelectedTextfontDict",
    "BarTextfontDict",
    "BarUnselectedDict",
    "BarUnselectedMarkerDict",
    "BarUnselectedTextfontDict",
    "BarpolarDict",
    "BarpolarHoverlabelDict",
    "BarpolarHoverlabelFontDict",
    "BarpolarLegendgrouptitleDict",
    "BarpolarLegendgrouptitleFontDict",
    "BarpolarMarkerColorBarDict",
    "BarpolarMarkerColorBarTickfontDict",
    "BarpolarMarkerColorBarTickformatstopDict",
    "BarpolarMarkerColorBarTitleDict",
    "BarpolarMarkerColorBarTitleFontDict",
    "BarpolarMarkerDict",
    "BarpolarMarkerLineDict",
    "BarpolarMarkerPatternDict",
    "BarpolarSelectedDict",
    "BarpolarSelectedMarkerDict",
    "BarpolarSelectedTextfontDict",
    "BarpolarUnselectedDict",
    "BarpolarUnselectedMarkerDict",
    "BarpolarUnselectedTextfontDict",
    "BoxDict",
    "BoxHoverlabelDict",
    "BoxHoverlabelFontDict",
    "BoxLegendgrouptitleDict",
    "BoxLegendgrouptitleFontDict",
    "BoxLineDict",
    "BoxMarkerDict",
    "BoxMarkerLineDict",
    "BoxSelectedDict",
    "BoxSelectedMarkerDict",
    "BoxUnselectedDict",
    "BoxUnselectedMarkerDict",
    "CandlestickDecreasingDict",
    "CandlestickDecreasingLineDict",
    "CandlestickDict",
    "CandlestickHoverlabelDict",
    "CandlestickHoverlabelFontDict",
    "CandlestickIncreasingDict",
    "CandlestickIncreasingLineDict",
    "CandlestickLegendgrouptitleDict",
    "CandlestickLegendgrouptitleFontDict",
    "CandlestickLineDict",
    "CarpetAaxisDict",
    "CarpetAaxisTickfontDict",
    "CarpetAaxisTickformatstopDict",
    "CarpetAaxisTitleDict",
    "CarpetAaxisTitleFontDict",
    "CarpetBaxisDict",
    "CarpetBaxisTickfontDict",
    "CarpetBaxisTickformatstopDict",
    "CarpetBaxisTitleDict",
    "CarpetBaxisTitleFontDict",
    "CarpetDict",
    "CarpetFontDict",
    "CarpetLegendgrouptitleDict",
    "CarpetLegendgrouptitleFontDict",
    "ChoroplethColorBarDict",
    "ChoroplethColorBarTickfontDict",
    "ChoroplethColorBarTickformatstopDict",
    "ChoroplethColorBarTitleDict",
    "ChoroplethColorBarTitleFontDict",
    "ChoroplethDict",
    "ChoroplethHoverlabelDict",
    "ChoroplethHoverlabelFontDict",
    "ChoroplethLegendgrouptitleDict",
    "ChoroplethLegendgrouptitleFontDict",
    "ChoroplethMarkerDict",
    "ChoroplethMarkerLineDict",
    "ChoroplethSelectedDict",
    "ChoroplethSelectedMarkerDict",
    "ChoroplethUnselectedDict",
    "ChoroplethUnselectedMarkerDict",
    "ChoroplethmapColorBarDict",
    "ChoroplethmapColorBarTickfontDict",
    "ChoroplethmapColorBarTickformatstopDict",
    "ChoroplethmapColorBarTitleDict",
    "ChoroplethmapColorBarTitleFontDict",
    "ChoroplethmapDict",
    "ChoroplethmapHoverlabelDict",
    "ChoroplethmapHoverlabelFontDict",
    "ChoroplethmapLegendgrouptitleDict",
    "ChoroplethmapLegendgrouptitleFontDict",
    "ChoroplethmapMarkerDict",
    "ChoroplethmapMarkerLineDict",
    "ChoroplethmapSelectedDict",
    "ChoroplethmapSelectedMarkerDict",
    "ChoroplethmapUnselectedDict",
    "ChoroplethmapUnselectedMarkerDict",
    "ConeColorBarDict",
    "ConeColorBarTickfontDict",
    "ConeColorBarTickformatstopDict",
    "ConeColorBarTitleDict",
    "ConeColorBarTitleFontDict",
    "ConeDict",
    "ConeHoverlabelDict",
    "ConeHoverlabelFontDict",
    "ConeLegendgrouptitleDict",
    "ConeLegendgrouptitleFontDict",
    "ConeLightingDict",
    "ConeLightpositionDict",
    "ContourColorBarDict",
    "ContourColorBarTickfontDict",
    "ContourColorBarTickformatstopDict",
    "ContourColorBarTitleDict",
    "ContourColorBarTitleFontDict",
    "ContourContoursDict",
    "ContourContoursLabelfontDict",
    "ContourDict",
    "ContourHoverlabelDict",
    "ContourHoverlabelFontDict",
    "ContourLegendgrouptitleDict",
    "ContourLegendgrouptitleFontDict",
    "ContourLineDict",
    "ContourTextfontDict",
    "ContourcarpetColorBarDict",
    "ContourcarpetColorBarTickfontDict",
    "ContourcarpetColorBarTickformatstopDict",
    "ContourcarpetColorBarTitleDict",
    "ContourcarpetColorBarTitleFontDict",
    "ContourcarpetContoursDict",
    "ContourcarpetContoursLabelfontDict",
    "ContourcarpetDict",
    "ContourcarpetLegendgrouptitleDict",
    "ContourcarpetLegendgrouptitleFontDict",
    "ContourcarpetLineDict",
    "DensitymapColorBarDict",
    "DensitymapColorBarTickfontDict",
    "DensitymapColorBarTickformatstopDict",
    "DensitymapColorBarTitleDict",
    "DensitymapColorBarTitleFontDict",
    "DensitymapDict",
    "DensitymapHoverlabelDict",
    "DensitymapHoverlabelFontDict",
    "DensitymapLegendgrouptitleDict",
    "DensitymapLegendgrouptitleFontDict",
    "FrameDict",
    "FunnelConnectorDict",
    "FunnelConnectorLineDict",
    "FunnelDict",
    "FunnelHoverlabelDict",
    "FunnelHoverlabelFontDict",
    "FunnelInsidetextfontDict",
    "FunnelLegendgrouptitleDict",
    "FunnelLegendgrouptitleFontDict",
    "FunnelMarkerColorBarDict",
    "FunnelMarkerColorBarTickfontDict",
    "FunnelMarkerColorBarTickformatstopDict",
    "FunnelMarkerColorBarTitleDict",
    "FunnelMarkerColorBarTitleFontDict",
    "FunnelMarkerDict",
    "FunnelMarkerLineDict",
    "FunnelOutsidetextfontDict",
    "FunnelTextfontDict",
    "FunnelareaDict",
    "FunnelareaDomainDict",
    "FunnelareaHoverlabelDict",
    "FunnelareaHoverlabelFontDict",
    "FunnelareaInsidetextfontDict",
    "FunnelareaLegendgrouptitleDict",
    "FunnelareaLegendgrouptitleFontDict",
    "FunnelareaMarkerDict",
    "FunnelareaMarkerLineDict",
    "FunnelareaMarkerPatternDict",
    "FunnelareaTextfontDict",
    "FunnelareaTitleDict",
    "FunnelareaTitleFontDict",
    "HeatmapColorBarDict",
    "HeatmapColorBarTickfontDict",
    "HeatmapColorBarTickformatstopDict",
    "HeatmapColorBarTitleDict",
    "HeatmapColorBarTitleFontDict",
    "HeatmapDict",
    "HeatmapHoverlabelDict",
    "HeatmapHoverlabelFontDict",
    "HeatmapLegendgrouptitleDict",
    "HeatmapLegendgrouptitleFontDict",
    "HeatmapTextfontDict",
    "Histogram2dColorBarDict",
    "Histogram2dColorBarTickfontDict",
    "Histogram2dColorBarTickformatstopDict",
    "Histogram2dColorBarTitleDict",
    "Histogram2dColorBarTitleFontDict",
    "Histogram2dContourColorBarDict",
    "Histogram2dContourColorBarTickfontDict",
    "Histogram2dContourColorBarTickformatstopDict",
    "Histogram2dContourColorBarTitleDict",
    "Histogram2dContourColorBarTitleFontDict",
    "Histogram2dContourContoursDict",
    "Histogram2dContourContoursLabelfontDict",
    "Histogram2dContourDict",
    "Histogram2dContourHoverlabelDict",
    "Histogram2dContourHoverlabelFontDict",
    "Histogram2dContourLegendgrouptitleDict",
    "Histogram2dContourLegendgrouptitleFontDict",
    "Histogram2dContourLineDict",
    "Histogram2dContourMarkerDict",
    "Histogram2dContourTextfontDict",
    "Histogram2dContourXBinsDict",
    "Histogram2dContourYBinsDict",
    "Histogram2dDict",
    "Histogram2dHoverlabelDict",
    "Histogram2dHoverlabelFontDict",
    "Histogram2dLegendgrouptitleDict",
    "Histogram2dLegendgrouptitleFontDict",
    "Histogram2dMarkerDict",
    "Histogram2dTextfontDict",
    "Histogram2dXBinsDict",
    "Histogram2dYBinsDict",
    "HistogramCumulativeDict",
    "HistogramDict",
    "HistogramErrorXDict",
    "HistogramErrorYDict",
    "HistogramHoverlabelDict",
    "HistogramHoverlabelFontDict",
    "HistogramInsidetextfontDict",
    "HistogramLegendgrouptitleDict",
    "HistogramLegendgrouptitleFontDict",
    "HistogramMarkerColorBarDict",
    "HistogramMarkerColorBarTickfontDict",
    "HistogramMarkerColorBarTickformatstopDict",
    "HistogramMarkerColorBarTitleDict",
    "HistogramMarkerColorBarTitleFontDict",
    "HistogramMarkerDict",
    "HistogramMarkerLineDict",
    "HistogramMarkerPatternDict",
    "HistogramOutsidetextfontDict",
    "HistogramSelectedDict",
    "HistogramSelectedMarkerDict",
    "HistogramSelectedTextfontDict",
    "HistogramTextfontDict",
    "HistogramUnselectedDict",
    "HistogramUnselectedMarkerDict",
    "HistogramUnselectedTextfontDict",
    "HistogramXBinsDict",
    "HistogramYBinsDict",
    "IcicleDict",
    "IcicleDomainDict",
    "IcicleHoverlabelDict",
    "IcicleHoverlabelFontDict",
    "IcicleInsidetextfontDict",
    "IcicleLeafDict",
    "IcicleLegendgrouptitleDict",
    "IcicleLegendgrouptitleFontDict",
    "IcicleMarkerColorBarDict",
    "IcicleMarkerColorBarTickfontDict",
    "IcicleMarkerColorBarTickformatstopDict",
    "IcicleMarkerColorBarTitleDict",
    "IcicleMarkerColorBarTitleFontDict",
    "IcicleMarkerDict",
    "IcicleMarkerLineDict",
    "IcicleMarkerPatternDict",
    "IcicleOutsidetextfontDict",
    "IciclePathbarDict",
    "IciclePathbarTextfontDict",
    "IcicleRootDict",
    "IcicleTextfontDict",
    "IcicleTilingDict",
    "ImageDict",
    "ImageHoverlabelDict",
    "ImageHoverlabelFontDict",
    "ImageLegendgrouptitleDict",
    "ImageLegendgrouptitleFontDict",
    "IndicatorDeltaDecreasingDict",
    "IndicatorDeltaDict",
    "IndicatorDeltaFontDict",
    "IndicatorDeltaIncreasingDict",
    "IndicatorDict",
    "IndicatorDomainDict",
    "IndicatorGaugeAxisDict",
    "IndicatorGaugeAxisTickfontDict",
    "IndicatorGaugeAxisTickformatstopDict",
    "IndicatorGaugeBarDict",
    "IndicatorGaugeBarLineDict",
    "IndicatorGaugeDict",
    "IndicatorGaugeStepDict",
    "IndicatorGaugeStepLineDict",
    "IndicatorGaugeThresholdDict",
    "IndicatorGaugeThresholdLineDict",
    "IndicatorLegendgrouptitleDict",
    "IndicatorLegendgrouptitleFontDict",
    "IndicatorNumberDict",
    "IndicatorNumberFontDict",
    "IndicatorTitleDict",
    "IndicatorTitleFontDict",
    "IsosurfaceCapsDict",
    "IsosurfaceCapsXDict",
    "IsosurfaceCapsYDict",
    "IsosurfaceCapsZDict",
    "IsosurfaceColorBarDict",
    "IsosurfaceColorBarTickfontDict",
    "IsosurfaceColorBarTickformatstopDict",
    "IsosurfaceColorBarTitleDict",
    "IsosurfaceColorBarTitleFontDict",
    "IsosurfaceContourDict",
    "IsosurfaceDict",
    "IsosurfaceHoverlabelDict",
    "IsosurfaceHoverlabelFontDict",
    "IsosurfaceLegendgrouptitleDict",
    "IsosurfaceLegendgrouptitleFontDict",
    "IsosurfaceLightingDict",
    "IsosurfaceLightpositionDict",
    "IsosurfaceSlicesDict",
    "IsosurfaceSlicesXDict",
    "IsosurfaceSlicesYDict",
    "IsosurfaceSlicesZDict",
    "IsosurfaceSpaceframeDict",
    "IsosurfaceSurfaceDict",
    "LayoutActiveselectionDict",
    "LayoutActiveshapeDict",
    "LayoutAnnotationDict",
    "LayoutAnnotationFontDict",
    "LayoutAnnotationHoverlabelDict",
    "LayoutAnnotationHoverlabelFontDict",
    "LayoutColoraxisColorBarDict",
    "LayoutColoraxisColorBarTickfontDict",
    "LayoutColoraxisColorBarTickformatstopDict",
    "LayoutColoraxisColorBarTitleDict",
    "LayoutColoraxisColorBarTitleFontDict",
    "LayoutColoraxisDict",
    "LayoutColorscaleDict",
    "LayoutDict",
    "LayoutFontDict",
    "LayoutGeoCenterDict",
    "LayoutGeoDict",
    "LayoutGeoDomainDict",
    "LayoutGeoLataxisDict",
    "LayoutGeoLonaxisDict",
    "LayoutGeoProjectionDict",
    "LayoutGeoProjectionRotationDict",
    "LayoutGridDict",
    "LayoutGridDomainDict",
    "LayoutHoverlabelDict",
    "LayoutHoverlabelFontDict",
    "LayoutHoverlabelGrouptitlefontDict",
    "LayoutImageDict",
    "LayoutLegendDict",
    "LayoutLegendFontDict",
    "LayoutLegendGrouptitlefontDict",
    "LayoutLegendTitleDict",
    "LayoutLegendTitleFontDict",
    "LayoutMapBoundsDict",
    "LayoutMapCenterDict",
    "LayoutMapDict",
    "LayoutMapDomainDict",
    "LayoutMapLayerCircleDict",
    "LayoutMapLayerDict",
    "LayoutMapLayerFillDict",
    "LayoutMapLayerLineDict",
    "LayoutMapLayerSymbolDict",
    "LayoutMapLayerSymbolTextfontDict",
    "LayoutMarginDict",
    "LayoutModebarDict",
    "LayoutNewselectionDict",
    "LayoutNewselectionLineDict",
    "LayoutNewshapeDict",
    "LayoutNewshapeLabelDict",
    "LayoutNewshapeLabelFontDict",
    "LayoutNewshapeLegendgrouptitleDict",
    "LayoutNewshapeLegendgrouptitleFontDict",
    "LayoutNewshapeLineDict",
    "LayoutPolarAngularAxisDict",
    "LayoutPolarAngularAxisTickfontDict",
    "LayoutPolarAngularAxisTickformatstopDict",
    "LayoutPolarDict",
    "LayoutPolarDomainDict",
    "LayoutPolarRadialAxisAutorangeoptionsDict",
    "LayoutPolarRadialAxisDict",
    "LayoutPolarRadialAxisTickfontDict",
    "LayoutPolarRadialAxisTickformatstopDict",
    "LayoutPolarRadialAxisTitleDict",
    "LayoutPolarRadialAxisTitleFontDict",
    "LayoutSceneAnnotationDict",
    "LayoutSceneAnnotationFontDict",
    "LayoutSceneAnnotationHoverlabelDict",
    "LayoutSceneAnnotationHoverlabelFontDict",
    "LayoutSceneAspectratioDict",
    "LayoutSceneCameraCenterDict",
    "LayoutSceneCameraDict",
    "LayoutSceneCameraEyeDict",
    "LayoutSceneCameraProjectionDict",
    "LayoutSceneCameraUpDict",
    "LayoutSceneDict",
    "LayoutSceneDomainDict",
    "LayoutSceneXAxisAutorangeoptionsDict",
    "LayoutSceneXAxisDict",
    "LayoutSceneXAxisTickfontDict",
    "LayoutSceneXAxisTickformatstopDict",
    "LayoutSceneXAxisTitleDict",
    "LayoutSceneXAxisTitleFontDict",
    "LayoutSceneYAxisAutorangeoptionsDict",
    "LayoutSceneYAxisDict",
    "LayoutSceneYAxisTickfontDict",
    "LayoutSceneYAxisTickformatstopDict",
    "LayoutSceneYAxisTitleDict",
    "LayoutSceneYAxisTitleFontDict",
    "LayoutSceneZAxisAutorangeoptionsDict",
    "LayoutSceneZAxisDict",
    "LayoutSceneZAxisTickfontDict",
    "LayoutSceneZAxisTickformatstopDict",
    "LayoutSceneZAxisTitleDict",
    "LayoutSceneZAxisTitleFontDict",
    "LayoutSelectionDict",
    "LayoutSelectionLineDict",
    "LayoutShapeDict",
    "LayoutShapeLabelDict",
    "LayoutShapeLabelFontDict",
    "LayoutShapeLegendgrouptitleDict",
    "LayoutShapeLegendgrouptitleFontDict",
    "LayoutShapeLineDict",
    "LayoutSliderCurrentvalueDict",
    "LayoutSliderCurrentvalueFontDict",
    "LayoutSliderDict",
    "LayoutSliderFontDict",
    "LayoutSliderPadDict",
    "LayoutSliderStepDict",
    "LayoutSliderTransitionDict",
    "LayoutSmithDict",
    "LayoutSmithDomainDict",
    "LayoutSmithImaginaryaxisDict",
    "LayoutSmithImaginaryaxisTickfontDict",
    "LayoutSmithRealaxisDict",
    "LayoutSmithRealaxisTickfontDict",
    "LayoutTemplateDataBarDict",
    "LayoutTemplateDataBarpolarDict",
    "LayoutTemplateDataBoxDict",
    "LayoutTemplateDataCandlestickDict",
    "LayoutTemplateDataCarpetDict",
    "LayoutTemplateDataChoroplethDict",
    "LayoutTemplateDataChoroplethmapDict",
    "LayoutTemplateDataConeDict",
    "LayoutTemplateDataContourDict",
    "LayoutTemplateDataContourcarpetDict",
    "LayoutTemplateDataDensitymapDict",
    "LayoutTemplateDataDict",
    "LayoutTemplateDataFunnelDict",
    "LayoutTemplateDataFunnelareaDict",
    "LayoutTemplateDataHeatmapDict",
    "LayoutTemplateDataHistogram2dContourDict",
    "LayoutTemplateDataHistogram2dDict",
    "LayoutTemplateDataHistogramDict",
    "LayoutTemplateDataIcicleDict",
    "LayoutTemplateDataImageDict",
    "LayoutTemplateDataIndicatorDict",
    "LayoutTemplateDataIsosurfaceDict",
    "LayoutTemplateDataMesh3dDict",
    "LayoutTemplateDataOhlcDict",
    "LayoutTemplateDataParcatsDict",
    "LayoutTemplateDataParcoordsDict",
    "LayoutTemplateDataPieDict",
    "LayoutTemplateDataQuiverDict",
    "LayoutTemplateDataSankeyDict",
    "LayoutTemplateDataScatter3dDict",
    "LayoutTemplateDataScatterDict",
    "LayoutTemplateDataScattercarpetDict",
    "LayoutTemplateDataScattergeoDict",
    "LayoutTemplateDataScatterglDict",
    "LayoutTemplateDataScattermapDict",
    "LayoutTemplateDataScatterpolarDict",
    "LayoutTemplateDataScatterpolarglDict",
    "LayoutTemplateDataScattersmithDict",
    "LayoutTemplateDataScatterternaryDict",
    "LayoutTemplateDataSplomDict",
    "LayoutTemplateDataStreamtubeDict",
    "LayoutTemplateDataSunburstDict",
    "LayoutTemplateDataSurfaceDict",
    "LayoutTemplateDataTableDict",
    "LayoutTemplateDataTreemapDict",
    "LayoutTemplateDataViolinDict",
    "LayoutTemplateDataVolumeDict",
    "LayoutTemplateDataWaterfallDict",
    "LayoutTemplateDict",
    "LayoutTemplateLayoutDict",
    "LayoutTernaryAaxisDict",
    "LayoutTernaryAaxisTickfontDict",
    "LayoutTernaryAaxisTickformatstopDict",
    "LayoutTernaryAaxisTitleDict",
    "LayoutTernaryAaxisTitleFontDict",
    "LayoutTernaryBaxisDict",
    "LayoutTernaryBaxisTickfontDict",
    "LayoutTernaryBaxisTickformatstopDict",
    "LayoutTernaryBaxisTitleDict",
    "LayoutTernaryBaxisTitleFontDict",
    "LayoutTernaryCaxisDict",
    "LayoutTernaryCaxisTickfontDict",
    "LayoutTernaryCaxisTickformatstopDict",
    "LayoutTernaryCaxisTitleDict",
    "LayoutTernaryCaxisTitleFontDict",
    "LayoutTernaryDict",
    "LayoutTernaryDomainDict",
    "LayoutTitleDict",
    "LayoutTitleFontDict",
    "LayoutTitlePadDict",
    "LayoutTitleSubtitleDict",
    "LayoutTitleSubtitleFontDict",
    "LayoutTransitionDict",
    "LayoutUniformtextDict",
    "LayoutUpdatemenuButtonDict",
    "LayoutUpdatemenuDict",
    "LayoutUpdatemenuFontDict",
    "LayoutUpdatemenuPadDict",
    "LayoutXAxisAutorangeoptionsDict",
    "LayoutXAxisDict",
    "LayoutXAxisMinorDict",
    "LayoutXAxisRangebreakDict",
    "LayoutXAxisRangeselectorButtonDict",
    "LayoutXAxisRangeselectorDict",
    "LayoutXAxisRangeselectorFontDict",
    "LayoutXAxisRangesliderDict",
    "LayoutXAxisRangesliderYAxisDict",
    "LayoutXAxisTickfontDict",
    "LayoutXAxisTickformatstopDict",
    "LayoutXAxisTitleDict",
    "LayoutXAxisTitleFontDict",
    "LayoutXAxisUnifiedhovertitleDict",
    "LayoutYAxisAutorangeoptionsDict",
    "LayoutYAxisDict",
    "LayoutYAxisMinorDict",
    "LayoutYAxisRangebreakDict",
    "LayoutYAxisTickfontDict",
    "LayoutYAxisTickformatstopDict",
    "LayoutYAxisTitleDict",
    "LayoutYAxisTitleFontDict",
    "LayoutYAxisUnifiedhovertitleDict",
    "Mesh3dColorBarDict",
    "Mesh3dColorBarTickfontDict",
    "Mesh3dColorBarTickformatstopDict",
    "Mesh3dColorBarTitleDict",
    "Mesh3dColorBarTitleFontDict",
    "Mesh3dContourDict",
    "Mesh3dDict",
    "Mesh3dHoverlabelDict",
    "Mesh3dHoverlabelFontDict",
    "Mesh3dLegendgrouptitleDict",
    "Mesh3dLegendgrouptitleFontDict",
    "Mesh3dLightingDict",
    "Mesh3dLightpositionDict",
    "OhlcDecreasingDict",
    "OhlcDecreasingLineDict",
    "OhlcDict",
    "OhlcHoverlabelDict",
    "OhlcHoverlabelFontDict",
    "OhlcIncreasingDict",
    "OhlcIncreasingLineDict",
    "OhlcLegendgrouptitleDict",
    "OhlcLegendgrouptitleFontDict",
    "OhlcLineDict",
    "ParcatsDict",
    "ParcatsDimensionDict",
    "ParcatsDomainDict",
    "ParcatsLabelfontDict",
    "ParcatsLegendgrouptitleDict",
    "ParcatsLegendgrouptitleFontDict",
    "ParcatsLineColorBarDict",
    "ParcatsLineColorBarTickfontDict",
    "ParcatsLineColorBarTickformatstopDict",
    "ParcatsLineColorBarTitleDict",
    "ParcatsLineColorBarTitleFontDict",
    "ParcatsLineDict",
    "ParcatsTickfontDict",
    "ParcoordsDict",
    "ParcoordsDimensionDict",
    "ParcoordsDomainDict",
    "ParcoordsLabelfontDict",
    "ParcoordsLegendgrouptitleDict",
    "ParcoordsLegendgrouptitleFontDict",
    "ParcoordsLineColorBarDict",
    "ParcoordsLineColorBarTickfontDict",
    "ParcoordsLineColorBarTickformatstopDict",
    "ParcoordsLineColorBarTitleDict",
    "ParcoordsLineColorBarTitleFontDict",
    "ParcoordsLineDict",
    "ParcoordsRangefontDict",
    "ParcoordsTickfontDict",
    "ParcoordsUnselectedDict",
    "ParcoordsUnselectedLineDict",
    "PieDict",
    "PieDomainDict",
    "PieHoverlabelDict",
    "PieHoverlabelFontDict",
    "PieInsidetextfontDict",
    "PieLegendgrouptitleDict",
    "PieLegendgrouptitleFontDict",
    "PieMarkerDict",
    "PieMarkerLineDict",
    "PieMarkerPatternDict",
    "PieOutsidetextfontDict",
    "PieTextfontDict",
    "PieTitleDict",
    "PieTitleFontDict",
    "QuiverDict",
    "QuiverHoverlabelDict",
    "QuiverHoverlabelFontDict",
    "QuiverLegendgrouptitleDict",
    "QuiverLegendgrouptitleFontDict",
    "QuiverMarkerColorBarDict",
    "QuiverMarkerColorBarTickfontDict",
    "QuiverMarkerColorBarTickformatstopDict",
    "QuiverMarkerColorBarTitleDict",
    "QuiverMarkerColorBarTitleFontDict",
    "QuiverMarkerDict",
    "QuiverMarkerLineDict",
    "QuiverSelectedDict",
    "QuiverSelectedMarkerDict",
    "QuiverSelectedMarkerLineDict",
    "QuiverSelectedTextfontDict",
    "QuiverTextfontDict",
    "QuiverUnselectedDict",
    "QuiverUnselectedMarkerDict",
    "QuiverUnselectedMarkerLineDict",
    "QuiverUnselectedTextfontDict",
    "SankeyDict",
    "SankeyDomainDict",
    "SankeyHoverlabelDict",
    "SankeyHoverlabelFontDict",
    "SankeyLegendgrouptitleDict",
    "SankeyLegendgrouptitleFontDict",
    "SankeyLinkColorscaleDict",
    "SankeyLinkDict",
    "SankeyLinkHoverlabelDict",
    "SankeyLinkHoverlabelFontDict",
    "SankeyLinkLineDict",
    "SankeyNodeDict",
    "SankeyNodeHoverlabelDict",
    "SankeyNodeHoverlabelFontDict",
    "SankeyNodeLineDict",
    "SankeyTextfontDict",
    "Scatter3dDict",
    "Scatter3dErrorXDict",
    "Scatter3dErrorYDict",
    "Scatter3dErrorZDict",
    "Scatter3dHoverlabelDict",
    "Scatter3dHoverlabelFontDict",
    "Scatter3dLegendgrouptitleDict",
    "Scatter3dLegendgrouptitleFontDict",
    "Scatter3dLineColorBarDict",
    "Scatter3dLineColorBarTickfontDict",
    "Scatter3dLineColorBarTickformatstopDict",
    "Scatter3dLineColorBarTitleDict",
    "Scatter3dLineColorBarTitleFontDict",
    "Scatter3dLineDict",
    "Scatter3dMarkerColorBarDict",
    "Scatter3dMarkerColorBarTickfontDict",
    "Scatter3dMarkerColorBarTickformatstopDict",
    "Scatter3dMarkerColorBarTitleDict",
    "Scatter3dMarkerColorBarTitleFontDict",
    "Scatter3dMarkerDict",
    "Scatter3dMarkerLineDict",
    "Scatter3dProjectionDict",
    "Scatter3dProjectionXDict",
    "Scatter3dProjectionYDict",
    "Scatter3dProjectionZDict",
    "Scatter3dTextfontDict",
    "ScatterDict",
    "ScatterErrorXDict",
    "ScatterErrorYDict",
    "ScatterFillgradientDict",
    "ScatterFillpatternDict",
    "ScatterHoverlabelDict",
    "ScatterHoverlabelFontDict",
    "ScatterLegendgrouptitleDict",
    "ScatterLegendgrouptitleFontDict",
    "ScatterLineDict",
    "ScatterMarkerColorBarDict",
    "ScatterMarkerColorBarTickfontDict",
    "ScatterMarkerColorBarTickformatstopDict",
    "ScatterMarkerColorBarTitleDict",
    "ScatterMarkerColorBarTitleFontDict",
    "ScatterMarkerDict",
    "ScatterMarkerGradientDict",
    "ScatterMarkerLineDict",
    "ScatterSelectedDict",
    "ScatterSelectedMarkerDict",
    "ScatterSelectedTextfontDict",
    "ScatterTextfontDict",
    "ScatterUnselectedDict",
    "ScatterUnselectedMarkerDict",
    "ScatterUnselectedTextfontDict",
    "ScattercarpetDict",
    "ScattercarpetHoverlabelDict",
    "ScattercarpetHoverlabelFontDict",
    "ScattercarpetLegendgrouptitleDict",
    "ScattercarpetLegendgrouptitleFontDict",
    "ScattercarpetLineDict",
    "ScattercarpetMarkerColorBarDict",
    "ScattercarpetMarkerColorBarTickfontDict",
    "ScattercarpetMarkerColorBarTickformatstopDict",
    "ScattercarpetMarkerColorBarTitleDict",
    "ScattercarpetMarkerColorBarTitleFontDict",
    "ScattercarpetMarkerDict",
    "ScattercarpetMarkerGradientDict",
    "ScattercarpetMarkerLineDict",
    "ScattercarpetSelectedDict",
    "ScattercarpetSelectedMarkerDict",
    "ScattercarpetSelectedTextfontDict",
    "ScattercarpetTextfontDict",
    "ScattercarpetUnselectedDict",
    "ScattercarpetUnselectedMarkerDict",
    "ScattercarpetUnselectedTextfontDict",
    "ScattergeoDict",
    "ScattergeoHoverlabelDict",
    "ScattergeoHoverlabelFontDict",
    "ScattergeoLegendgrouptitleDict",
    "ScattergeoLegendgrouptitleFontDict",
    "ScattergeoLineDict",
    "ScattergeoMarkerColorBarDict",
    "ScattergeoMarkerColorBarTickfontDict",
    "ScattergeoMarkerColorBarTickformatstopDict",
    "ScattergeoMarkerColorBarTitleDict",
    "ScattergeoMarkerColorBarTitleFontDict",
    "ScattergeoMarkerDict",
    "ScattergeoMarkerGradientDict",
    "ScattergeoMarkerLineDict",
    "ScattergeoSelectedDict",
    "ScattergeoSelectedMarkerDict",
    "ScattergeoSelectedTextfontDict",
    "ScattergeoTextfontDict",
    "ScattergeoUnselectedDict",
    "ScattergeoUnselectedMarkerDict",
    "ScattergeoUnselectedTextfontDict",
    "ScatterglDict",
    "ScatterglErrorXDict",
    "ScatterglErrorYDict",
    "ScatterglHoverlabelDict",
    "ScatterglHoverlabelFontDict",
    "ScatterglLegendgrouptitleDict",
    "ScatterglLegendgrouptitleFontDict",
    "ScatterglLineDict",
    "ScatterglMarkerColorBarDict",
    "ScatterglMarkerColorBarTickfontDict",
    "ScatterglMarkerColorBarTickformatstopDict",
    "ScatterglMarkerColorBarTitleDict",
    "ScatterglMarkerColorBarTitleFontDict",
    "ScatterglMarkerDict",
    "ScatterglMarkerLineDict",
    "ScatterglSelectedDict",
    "ScatterglSelectedMarkerDict",
    "ScatterglSelectedTextfontDict",
    "ScatterglTextfontDict",
    "ScatterglUnselectedDict",
    "ScatterglUnselectedMarkerDict",
    "ScatterglUnselectedTextfontDict",
    "ScattermapClusterDict",
    "ScattermapDict",
    "ScattermapHoverlabelDict",
    "ScattermapHoverlabelFontDict",
    "ScattermapLegendgrouptitleDict",
    "ScattermapLegendgrouptitleFontDict",
    "ScattermapLineDict",
    "ScattermapMarkerColorBarDict",
    "ScattermapMarkerColorBarTickfontDict",
    "ScattermapMarkerColorBarTickformatstopDict",
    "ScattermapMarkerColorBarTitleDict",
    "ScattermapMarkerColorBarTitleFontDict",
    "ScattermapMarkerDict",
    "ScattermapSelectedDict",
    "ScattermapSelectedMarkerDict",
    "ScattermapTextfontDict",
    "ScattermapUnselectedDict",
    "ScattermapUnselectedMarkerDict",
    "ScatterpolarDict",
    "ScatterpolarHoverlabelDict",
    "ScatterpolarHoverlabelFontDict",
    "ScatterpolarLegendgrouptitleDict",
    "ScatterpolarLegendgrouptitleFontDict",
    "ScatterpolarLineDict",
    "ScatterpolarMarkerColorBarDict",
    "ScatterpolarMarkerColorBarTickfontDict",
    "ScatterpolarMarkerColorBarTickformatstopDict",
    "ScatterpolarMarkerColorBarTitleDict",
    "ScatterpolarMarkerColorBarTitleFontDict",
    "ScatterpolarMarkerDict",
    "ScatterpolarMarkerGradientDict",
    "ScatterpolarMarkerLineDict",
    "ScatterpolarSelectedDict",
    "ScatterpolarSelectedMarkerDict",
    "ScatterpolarSelectedTextfontDict",
    "ScatterpolarTextfontDict",
    "ScatterpolarUnselectedDict",
    "ScatterpolarUnselectedMarkerDict",
    "ScatterpolarUnselectedTextfontDict",
    "ScatterpolarglDict",
    "ScatterpolarglHoverlabelDict",
    "ScatterpolarglHoverlabelFontDict",
    "ScatterpolarglLegendgrouptitleDict",
    "ScatterpolarglLegendgrouptitleFontDict",
    "ScatterpolarglLineDict",
    "ScatterpolarglMarkerColorBarDict",
    "ScatterpolarglMarkerColorBarTickfontDict",
    "ScatterpolarglMarkerColorBarTickformatstopDict",
    "ScatterpolarglMarkerColorBarTitleDict",
    "ScatterpolarglMarkerColorBarTitleFontDict",
    "ScatterpolarglMarkerDict",
    "ScatterpolarglMarkerLineDict",
    "ScatterpolarglSelectedDict",
    "ScatterpolarglSelectedMarkerDict",
    "ScatterpolarglSelectedTextfontDict",
    "ScatterpolarglTextfontDict",
    "ScatterpolarglUnselectedDict",
    "ScatterpolarglUnselectedMarkerDict",
    "ScatterpolarglUnselectedTextfontDict",
    "ScattersmithDict",
    "ScattersmithHoverlabelDict",
    "ScattersmithHoverlabelFontDict",
    "ScattersmithLegendgrouptitleDict",
    "ScattersmithLegendgrouptitleFontDict",
    "ScattersmithLineDict",
    "ScattersmithMarkerColorBarDict",
    "ScattersmithMarkerColorBarTickfontDict",
    "ScattersmithMarkerColorBarTickformatstopDict",
    "ScattersmithMarkerColorBarTitleDict",
    "ScattersmithMarkerColorBarTitleFontDict",
    "ScattersmithMarkerDict",
    "ScattersmithMarkerGradientDict",
    "ScattersmithMarkerLineDict",
    "ScattersmithSelectedDict",
    "ScattersmithSelectedMarkerDict",
    "ScattersmithSelectedTextfontDict",
    "ScattersmithTextfontDict",
    "ScattersmithUnselectedDict",
    "ScattersmithUnselectedMarkerDict",
    "ScattersmithUnselectedTextfontDict",
    "ScatterternaryDict",
    "ScatterternaryHoverlabelDict",
    "ScatterternaryHoverlabelFontDict",
    "ScatterternaryLegendgrouptitleDict",
    "ScatterternaryLegendgrouptitleFontDict",
    "ScatterternaryLineDict",
    "ScatterternaryMarkerColorBarDict",
    "ScatterternaryMarkerColorBarTickfontDict",
    "ScatterternaryMarkerColorBarTickformatstopDict",
    "ScatterternaryMarkerColorBarTitleDict",
    "ScatterternaryMarkerColorBarTitleFontDict",
    "ScatterternaryMarkerDict",
    "ScatterternaryMarkerGradientDict",
    "ScatterternaryMarkerLineDict",
    "ScatterternarySelectedDict",
    "ScatterternarySelectedMarkerDict",
    "ScatterternarySelectedTextfontDict",
    "ScatterternaryTextfontDict",
    "ScatterternaryUnselectedDict",
    "ScatterternaryUnselectedMarkerDict",
    "ScatterternaryUnselectedTextfontDict",
    "SplomDiagonalDict",
    "SplomDict",
    "SplomDimensionAxisDict",
    "SplomDimensionDict",
    "SplomHoverlabelDict",
    "SplomHoverlabelFontDict",
    "SplomLegendgrouptitleDict",
    "SplomLegendgrouptitleFontDict",
    "SplomMarkerColorBarDict",
    "SplomMarkerColorBarTickfontDict",
    "SplomMarkerColorBarTickformatstopDict",
    "SplomMarkerColorBarTitleDict",
    "SplomMarkerColorBarTitleFontDict",
    "SplomMarkerDict",
    "SplomMarkerLineDict",
    "SplomSelectedDict",
    "SplomSelectedMarkerDict",
    "SplomUnselectedDict",
    "SplomUnselectedMarkerDict",
    "StreamtubeColorBarDict",
    "StreamtubeColorBarTickfontDict",
    "StreamtubeColorBarTickformatstopDict",
    "StreamtubeColorBarTitleDict",
    "StreamtubeColorBarTitleFontDict",
    "StreamtubeDict",
    "StreamtubeHoverlabelDict",
    "StreamtubeHoverlabelFontDict",
    "StreamtubeLegendgrouptitleDict",
    "StreamtubeLegendgrouptitleFontDict",
    "StreamtubeLightingDict",
    "StreamtubeLightpositionDict",
    "StreamtubeStartsDict",
    "SunburstDict",
    "SunburstDomainDict",
    "SunburstHoverlabelDict",
    "SunburstHoverlabelFontDict",
    "SunburstInsidetextfontDict",
    "SunburstLeafDict",
    "SunburstLegendgrouptitleDict",
    "SunburstLegendgrouptitleFontDict",
    "SunburstMarkerColorBarDict",
    "SunburstMarkerColorBarTickfontDict",
    "SunburstMarkerColorBarTickformatstopDict",
    "SunburstMarkerColorBarTitleDict",
    "SunburstMarkerColorBarTitleFontDict",
    "SunburstMarkerDict",
    "SunburstMarkerLineDict",
    "SunburstMarkerPatternDict",
    "SunburstOutsidetextfontDict",
    "SunburstRootDict",
    "SunburstTextfontDict",
    "SurfaceColorBarDict",
    "SurfaceColorBarTickfontDict",
    "SurfaceColorBarTickformatstopDict",
    "SurfaceColorBarTitleDict",
    "SurfaceColorBarTitleFontDict",
    "SurfaceContoursDict",
    "SurfaceContoursXDict",
    "SurfaceContoursXProjectDict",
    "SurfaceContoursYDict",
    "SurfaceContoursYProjectDict",
    "SurfaceContoursZDict",
    "SurfaceContoursZProjectDict",
    "SurfaceDict",
    "SurfaceHoverlabelDict",
    "SurfaceHoverlabelFontDict",
    "SurfaceLegendgrouptitleDict",
    "SurfaceLegendgrouptitleFontDict",
    "SurfaceLightingDict",
    "SurfaceLightpositionDict",
    "TableCellsDict",
    "TableCellsFillDict",
    "TableCellsFontDict",
    "TableCellsLineDict",
    "TableDict",
    "TableDomainDict",
    "TableHeaderDict",
    "TableHeaderFillDict",
    "TableHeaderFontDict",
    "TableHeaderLineDict",
    "TableHoverlabelDict",
    "TableHoverlabelFontDict",
    "TableLegendgrouptitleDict",
    "TableLegendgrouptitleFontDict",
    "TreemapDict",
    "TreemapDomainDict",
    "TreemapHoverlabelDict",
    "TreemapHoverlabelFontDict",
    "TreemapInsidetextfontDict",
    "TreemapLegendgrouptitleDict",
    "TreemapLegendgrouptitleFontDict",
    "TreemapMarkerColorBarDict",
    "TreemapMarkerColorBarTickfontDict",
    "TreemapMarkerColorBarTickformatstopDict",
    "TreemapMarkerColorBarTitleDict",
    "TreemapMarkerColorBarTitleFontDict",
    "TreemapMarkerDict",
    "TreemapMarkerLineDict",
    "TreemapMarkerPadDict",
    "TreemapMarkerPatternDict",
    "TreemapOutsidetextfontDict",
    "TreemapPathbarDict",
    "TreemapPathbarTextfontDict",
    "TreemapRootDict",
    "TreemapTextfontDict",
    "TreemapTilingDict",
    "ViolinBoxDict",
    "ViolinBoxLineDict",
    "ViolinDict",
    "ViolinHoverlabelDict",
    "ViolinHoverlabelFontDict",
    "ViolinLegendgrouptitleDict",
    "ViolinLegendgrouptitleFontDict",
    "ViolinLineDict",
    "ViolinMarkerDict",
    "ViolinMarkerLineDict",
    "ViolinMeanlineDict",
    "ViolinSelectedDict",
    "ViolinSelectedMarkerDict",
    "ViolinUnselectedDict",
    "ViolinUnselectedMarkerDict",
    "VolumeCapsDict",
    "VolumeCapsXDict",
    "VolumeCapsYDict",
    "VolumeCapsZDict",
    "VolumeColorBarDict",
    "VolumeColorBarTickfontDict",
    "VolumeColorBarTickformatstopDict",
    "VolumeColorBarTitleDict",
    "VolumeColorBarTitleFontDict",
    "VolumeContourDict",
    "VolumeDict",
    "VolumeHoverlabelDict",
    "VolumeHoverlabelFontDict",
    "VolumeLegendgrouptitleDict",
    "VolumeLegendgrouptitleFontDict",
    "VolumeLightingDict",
    "VolumeLightpositionDict",
    "VolumeSlicesDict",
    "VolumeSlicesXDict",
    "VolumeSlicesYDict",
    "VolumeSlicesZDict",
    "VolumeSpaceframeDict",
    "VolumeSurfaceDict",
    "WaterfallConnectorDict",
    "WaterfallConnectorLineDict",
    "WaterfallDecreasingDict",
    "WaterfallDecreasingMarkerDict",
    "WaterfallDecreasingMarkerLineDict",
    "WaterfallDict",
    "WaterfallHoverlabelDict",
    "WaterfallHoverlabelFontDict",
    "WaterfallIncreasingDict",
    "WaterfallIncreasingMarkerDict",
    "WaterfallIncreasingMarkerLineDict",
    "WaterfallInsidetextfontDict",
    "WaterfallLegendgrouptitleDict",
    "WaterfallLegendgrouptitleFontDict",
    "WaterfallOutsidetextfontDict",
    "WaterfallTextfontDict",
    "WaterfallTotalsDict",
    "WaterfallTotalsMarkerDict",
    "WaterfallTotalsMarkerLineDict",
]

TraceDict: TypeAlias = "BarDict | BarpolarDict | BoxDict | CandlestickDict | CarpetDict | ChoroplethDict | ChoroplethmapDict | ConeDict | ContourDict | ContourcarpetDict | DensitymapDict | FunnelDict | FunnelareaDict | HeatmapDict | Histogram2dContourDict | Histogram2dDict | HistogramDict | IcicleDict | ImageDict | IndicatorDict | IsosurfaceDict | Mesh3dDict | OhlcDict | ParcatsDict | ParcoordsDict | PieDict | QuiverDict | SankeyDict | Scatter3dDict | ScatterDict | ScattercarpetDict | ScattergeoDict | ScatterglDict | ScattermapDict | ScatterpolarDict | ScatterpolarglDict | ScattersmithDict | ScatterternaryDict | SplomDict | StreamtubeDict | SunburstDict | SurfaceDict | TableDict | TreemapDict | ViolinDict | VolumeDict | WaterfallDict"


class BarDict(TypedDict, total=False):
    type: Literal["bar"]
    alignmentgroup: str | float | None
    base: Any
    cliponaxis: bool | None
    constraintext: Literal["inside", "outside", "both", "none"] | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    dx: SupportsFloat | None
    dy: SupportsFloat | None
    error_x: _go.bar.ErrorX | BarErrorXDict | None
    error_y: _go.bar.ErrorY | BarErrorYDict | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.bar.Hoverlabel | BarHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    insidetextanchor: Literal["end", "middle", "start"] | None
    insidetextfont: _go.bar.Insidetextfont | BarInsidetextfontDict | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: _go.bar.Legendgrouptitle | BarLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    marker: _go.bar.Marker | BarMarkerDict | None
    meta: Any
    name: str | float | None
    offset: SupportsFloat | ArrayLike[SupportsFloat] | None
    offsetgroup: str | float | None
    opacity: SupportsFloat | None
    orientation: Literal["v", "h"] | None
    outsidetextfont: _go.bar.Outsidetextfont | BarOutsidetextfontDict | None
    selected: _go.bar.Selected | BarSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    text: str | float | ArrayLike[(str | float)] | None
    textangle: SupportsFloat | None
    textfont: _go.bar.Textfont | BarTextfontDict | None
    textposition: (
        Literal["inside", "outside", "auto", "none"]
        | ArrayLike[Literal["inside", "outside", "auto", "none"]]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    uid: str | float | None
    uirevision: Any
    unselected: _go.bar.Unselected | BarUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None
    width: SupportsFloat | ArrayLike[SupportsFloat] | None
    x0: Any
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    xcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    xhoverformat: str | float | None
    xperiod0: Any
    xperiod: Any
    xperiodalignment: Literal["start", "middle", "end"] | None
    y0: Any
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yaxis: str | None
    ycalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    yhoverformat: str | float | None
    yperiod0: Any
    yperiod: Any
    yperiodalignment: Literal["start", "middle", "end"] | None
    zorder: int | None


class BarErrorXDict(TypedDict, total=False):
    array: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    arrayminus: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    color: Color | None
    copy_ystyle: bool | None
    symmetric: bool | None
    thickness: SupportsFloat | None
    traceref: int | None
    tracerefminus: int | None
    type: Literal["percent", "constant", "sqrt", "data"] | None
    value: SupportsFloat | None
    valueminus: SupportsFloat | None
    visible: bool | None
    width: SupportsFloat | None


class BarErrorYDict(TypedDict, total=False):
    array: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    arrayminus: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    color: Color | None
    symmetric: bool | None
    thickness: SupportsFloat | None
    traceref: int | None
    tracerefminus: int | None
    type: Literal["percent", "constant", "sqrt", "data"] | None
    value: SupportsFloat | None
    valueminus: SupportsFloat | None
    visible: bool | None
    width: SupportsFloat | None


class BarHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.bar.hoverlabel.Font | BarHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


class BarHoverlabelFontDict(TypedDict, total=False):
    color: Color | ArrayLike[Color] | None
    family: str | ArrayLike[str] | None
    lineposition: (
        Literal["under", "over", "through", "none"]
        | str
        | ArrayLike[(Literal["under", "over", "through", "none"] | str)]
        | None
    )
    shadow: str | float | ArrayLike[(str | float)] | None
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    style: Literal["normal", "italic"] | ArrayLike[Literal["normal", "italic"]] | None
    textcase: (
        Literal["normal", "word caps", "upper", "lower"]
        | ArrayLike[Literal["normal", "word caps", "upper", "lower"]]
        | None
    )
    variant: (
        Literal[
            "normal",
            "small-caps",
            "all-small-caps",
            "all-petite-caps",
            "petite-caps",
            "unicase",
        ]
        | ArrayLike[
            Literal[
                "normal",
                "small-caps",
                "all-small-caps",
                "all-petite-caps",
                "petite-caps",
                "unicase",
            ]
        ]
        | None
    )
    weight: (
        int
        | Literal["normal", "bold"]
        | ArrayLike[(int | Literal["normal", "bold"])]
        | None
    )


BarInsidetextfontDict: TypeAlias = BarHoverlabelFontDict


class BarLegendgrouptitleDict(TypedDict, total=False):
    font: _go.bar.legendgrouptitle.Font | BarLegendgrouptitleFontDict | None
    text: str | float | None


class BarLegendgrouptitleFontDict(TypedDict, total=False):
    color: Color | None
    family: str | None
    lineposition: Literal["under", "over", "through", "none"] | str | None
    shadow: str | float | None
    size: SupportsFloat | None
    style: Literal["normal", "italic"] | None
    textcase: Literal["normal", "word caps", "upper", "lower"] | None
    variant: (
        Literal[
            "normal",
            "small-caps",
            "all-small-caps",
            "all-petite-caps",
            "petite-caps",
            "unicase",
        ]
        | None
    )
    weight: int | Literal["normal", "bold"] | None


class BarMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.bar.marker.colorbar.Tickfont | BarMarkerColorBarTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.bar.marker.colorbar.Tickformatstop
        | BarMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.bar.marker.colorbar.Tickformatstop | BarMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.bar.marker.colorbar.Title | BarMarkerColorBarTitleDict | str | float | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


BarMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


class BarMarkerColorBarTickformatstopDict(TypedDict, total=False):
    dtickrange: ArrayLike[Any] | None
    enabled: bool | None
    name: str | float | None
    templateitemname: str | float | None
    value: str | float | None


class BarMarkerColorBarTitleDict(TypedDict, total=False):
    font: _go.bar.marker.colorbar.title.Font | BarMarkerColorBarTitleFontDict | None
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


BarMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class BarMarkerDict(TypedDict, total=False):
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.bar.marker.ColorBar | BarMarkerColorBarDict | None
    colorscale: Colorscale | None
    cornerradius: Any
    line: _go.bar.marker.Line | BarMarkerLineDict | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None
    pattern: _go.bar.marker.Pattern | BarMarkerPatternDict | None
    reversescale: bool | None
    showscale: bool | None


class BarMarkerLineDict(TypedDict, total=False):
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorscale: Colorscale | None
    reversescale: bool | None
    width: SupportsFloat | ArrayLike[SupportsFloat] | None


class BarMarkerPatternDict(TypedDict, total=False):
    bgcolor: Color | ArrayLike[Color] | None
    fgcolor: Color | ArrayLike[Color] | None
    fgopacity: SupportsFloat | None
    fillmode: Literal["replace", "overlay"] | None
    path: str | float | ArrayLike[(str | float)] | None
    shape: (
        Literal["", "/", "\\", "x", "-", "|", "+", "."]
        | ArrayLike[(Literal["", "/", "\\", "x", "-", "|", "+", "."])]
        | None
    )
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    solidity: SupportsFloat | ArrayLike[SupportsFloat] | None


BarOutsidetextfontDict: TypeAlias = BarHoverlabelFontDict


class BarSelectedDict(TypedDict, total=False):
    marker: _go.bar.selected.Marker | BarSelectedMarkerDict | None
    textfont: _go.bar.selected.Textfont | BarSelectedTextfontDict | None


class BarSelectedMarkerDict(TypedDict, total=False):
    color: Color | None
    opacity: SupportsFloat | None


class BarSelectedTextfontDict(TypedDict, total=False):
    color: Color | None


BarTextfontDict: TypeAlias = BarHoverlabelFontDict


class BarUnselectedDict(TypedDict, total=False):
    marker: _go.bar.unselected.Marker | BarUnselectedMarkerDict | None
    textfont: _go.bar.unselected.Textfont | BarUnselectedTextfontDict | None


BarUnselectedMarkerDict: TypeAlias = BarSelectedMarkerDict


BarUnselectedTextfontDict: TypeAlias = BarSelectedTextfontDict


class BarpolarDict(TypedDict, total=False):
    type: Literal["barpolar"]
    base: Any
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    dr: SupportsFloat | None
    dtheta: SupportsFloat | None
    hoverinfo: (
        Literal["r", "theta", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["r", "theta", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.barpolar.Hoverlabel | BarpolarHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.barpolar.Legendgrouptitle | BarpolarLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    marker: _go.barpolar.Marker | BarpolarMarkerDict | None
    meta: Any
    name: str | float | None
    offset: SupportsFloat | ArrayLike[SupportsFloat] | None
    opacity: SupportsFloat | None
    r0: Any
    r: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    selected: _go.barpolar.Selected | BarpolarSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    subplot: str | None
    text: str | float | ArrayLike[(str | float)] | None
    theta0: Any
    theta: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    thetaunit: Literal["radians", "degrees", "gradians"] | None
    uid: str | float | None
    uirevision: Any
    unselected: _go.barpolar.Unselected | BarpolarUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None
    width: SupportsFloat | ArrayLike[SupportsFloat] | None


class BarpolarHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.barpolar.hoverlabel.Font | BarpolarHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


BarpolarHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class BarpolarLegendgrouptitleDict(TypedDict, total=False):
    font: _go.barpolar.legendgrouptitle.Font | BarpolarLegendgrouptitleFontDict | None
    text: str | float | None


BarpolarLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class BarpolarMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.barpolar.marker.colorbar.Tickfont
        | BarpolarMarkerColorBarTickfontDict
        | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.barpolar.marker.colorbar.Tickformatstop
        | BarpolarMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.barpolar.marker.colorbar.Tickformatstop
            | BarpolarMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.barpolar.marker.colorbar.Title
        | BarpolarMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


BarpolarMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


BarpolarMarkerColorBarTickformatstopDict: TypeAlias = (
    BarMarkerColorBarTickformatstopDict
)


class BarpolarMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.barpolar.marker.colorbar.title.Font
        | BarpolarMarkerColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


BarpolarMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class BarpolarMarkerDict(TypedDict, total=False):
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.barpolar.marker.ColorBar | BarpolarMarkerColorBarDict | None
    colorscale: Colorscale | None
    line: _go.barpolar.marker.Line | BarpolarMarkerLineDict | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None
    pattern: _go.barpolar.marker.Pattern | BarpolarMarkerPatternDict | None
    reversescale: bool | None
    showscale: bool | None


BarpolarMarkerLineDict: TypeAlias = BarMarkerLineDict


BarpolarMarkerPatternDict: TypeAlias = BarMarkerPatternDict


class BarpolarSelectedDict(TypedDict, total=False):
    marker: _go.barpolar.selected.Marker | BarpolarSelectedMarkerDict | None
    textfont: _go.barpolar.selected.Textfont | BarpolarSelectedTextfontDict | None


BarpolarSelectedMarkerDict: TypeAlias = BarSelectedMarkerDict


BarpolarSelectedTextfontDict: TypeAlias = BarSelectedTextfontDict


class BarpolarUnselectedDict(TypedDict, total=False):
    marker: _go.barpolar.unselected.Marker | BarpolarUnselectedMarkerDict | None
    textfont: _go.barpolar.unselected.Textfont | BarpolarUnselectedTextfontDict | None


BarpolarUnselectedMarkerDict: TypeAlias = BarSelectedMarkerDict


BarpolarUnselectedTextfontDict: TypeAlias = BarSelectedTextfontDict


class BoxDict(TypedDict, total=False):
    type: Literal["box"]
    alignmentgroup: str | float | None
    boxmean: Literal[True, "sd", False] | None
    boxpoints: Literal["all", "outliers", "suspectedoutliers", False] | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    dx: SupportsFloat | None
    dy: SupportsFloat | None
    fillcolor: Color | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.box.Hoverlabel | BoxHoverlabelDict | None
    hoveron: Literal["boxes", "points"] | str | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    jitter: SupportsFloat | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: _go.box.Legendgrouptitle | BoxLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.box.Line | BoxLineDict | None
    lowerfence: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    marker: _go.box.Marker | BoxMarkerDict | None
    mean: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    median: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    meta: Any
    name: str | float | None
    notched: bool | None
    notchspan: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    notchwidth: SupportsFloat | None
    offsetgroup: str | float | None
    opacity: SupportsFloat | None
    orientation: Literal["v", "h"] | None
    pointpos: SupportsFloat | None
    q1: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    q3: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    quartilemethod: Literal["linear", "exclusive", "inclusive"] | None
    sd: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    sdmultiple: SupportsFloat | None
    selected: _go.box.Selected | BoxSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    showwhiskers: bool | None
    sizemode: Literal["quartiles", "sd"] | None
    text: str | float | ArrayLike[(str | float)] | None
    uid: str | float | None
    uirevision: Any
    unselected: _go.box.Unselected | BoxUnselectedDict | None
    upperfence: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    visible: Literal[True, False, "legendonly"] | None
    whiskerwidth: SupportsFloat | None
    width: SupportsFloat | None
    x0: Any
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    xcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    xhoverformat: str | float | None
    xperiod0: Any
    xperiod: Any
    xperiodalignment: Literal["start", "middle", "end"] | None
    y0: Any
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yaxis: str | None
    ycalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    yhoverformat: str | float | None
    yperiod0: Any
    yperiod: Any
    yperiodalignment: Literal["start", "middle", "end"] | None
    zorder: int | None


class BoxHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.box.hoverlabel.Font | BoxHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


BoxHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class BoxLegendgrouptitleDict(TypedDict, total=False):
    font: _go.box.legendgrouptitle.Font | BoxLegendgrouptitleFontDict | None
    text: str | float | None


BoxLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class BoxLineDict(TypedDict, total=False):
    color: Color | None
    width: SupportsFloat | None


class BoxMarkerDict(TypedDict, total=False):
    angle: SupportsFloat | None
    color: Color | None
    line: _go.box.marker.Line | BoxMarkerLineDict | None
    opacity: SupportsFloat | None
    outliercolor: Color | None
    size: SupportsFloat | None
    symbol: str | float | None


class BoxMarkerLineDict(TypedDict, total=False):
    color: Color | None
    outliercolor: Color | None
    outlierwidth: SupportsFloat | None
    width: SupportsFloat | None


class BoxSelectedDict(TypedDict, total=False):
    marker: _go.box.selected.Marker | BoxSelectedMarkerDict | None


class BoxSelectedMarkerDict(TypedDict, total=False):
    color: Color | None
    opacity: SupportsFloat | None
    size: SupportsFloat | None


class BoxUnselectedDict(TypedDict, total=False):
    marker: _go.box.unselected.Marker | BoxUnselectedMarkerDict | None


BoxUnselectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


class CandlestickDecreasingDict(TypedDict, total=False):
    fillcolor: Color | None
    line: _go.candlestick.decreasing.Line | CandlestickDecreasingLineDict | None


CandlestickDecreasingLineDict: TypeAlias = BoxLineDict


class CandlestickDict(TypedDict, total=False):
    type: Literal["candlestick"]
    close: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    decreasing: _go.candlestick.Decreasing | CandlestickDecreasingDict | None
    high: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.candlestick.Hoverlabel | CandlestickHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    increasing: _go.candlestick.Increasing | CandlestickIncreasingDict | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.candlestick.Legendgrouptitle | CandlestickLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.candlestick.Line | CandlestickLineDict | None
    low: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    open: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    selectedpoints: Any
    showlegend: bool | None
    text: str | float | ArrayLike[(str | float)] | None
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None
    whiskerwidth: SupportsFloat | None
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    xcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    xhoverformat: str | float | None
    xperiod0: Any
    xperiod: Any
    xperiodalignment: Literal["start", "middle", "end"] | None
    yaxis: str | None
    yhoverformat: str | float | None
    zorder: int | None


class CandlestickHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.candlestick.hoverlabel.Font | CandlestickHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None
    split: bool | None


CandlestickHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class CandlestickIncreasingDict(TypedDict, total=False):
    fillcolor: Color | None
    line: _go.candlestick.increasing.Line | CandlestickIncreasingLineDict | None


CandlestickIncreasingLineDict: TypeAlias = BoxLineDict


class CandlestickLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.candlestick.legendgrouptitle.Font
        | CandlestickLegendgrouptitleFontDict
        | None
    )
    text: str | float | None


CandlestickLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class CandlestickLineDict(TypedDict, total=False):
    width: SupportsFloat | None


class CarpetAaxisDict(TypedDict, total=False):
    arraydtick: int | None
    arraytick0: int | None
    autorange: Literal[True, False, "reversed"] | None
    autotypenumbers: Literal["convert types", "strict"] | None
    categoryarray: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    categoryorder: (
        Literal["trace", "category ascending", "category descending", "array"] | None
    )
    cheatertype: Literal["index", "value"] | None
    color: Color | None
    dtick: SupportsFloat | None
    endline: bool | None
    endlinecolor: Color | None
    endlinewidth: SupportsFloat | None
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    fixedrange: bool | None
    gridcolor: Color | None
    griddash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    gridwidth: SupportsFloat | None
    labelalias: Any
    labelpadding: int | None
    labelprefix: str | float | None
    labelsuffix: str | float | None
    linecolor: Color | None
    linewidth: SupportsFloat | None
    minexponent: SupportsFloat | None
    minorgridcolor: Color | None
    minorgridcount: int | None
    minorgriddash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    minorgridwidth: SupportsFloat | None
    nticks: int | None
    range: ArrayLike[Any] | None
    rangemode: Literal["normal", "tozero", "nonnegative"] | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showgrid: bool | None
    showline: bool | None
    showticklabels: Literal["start", "end", "both", "none"] | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    smoothing: SupportsFloat | None
    startline: bool | None
    startlinecolor: Color | None
    startlinewidth: SupportsFloat | None
    tick0: SupportsFloat | None
    tickangle: SupportsFloat | None
    tickfont: _go.carpet.aaxis.Tickfont | CarpetAaxisTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.carpet.aaxis.Tickformatstop | CarpetAaxisTickformatstopDict | None
    )
    tickformatstops: (
        Sequence[_go.carpet.aaxis.Tickformatstop | CarpetAaxisTickformatstopDict] | None
    )
    tickmode: Literal["linear", "array"] | None
    tickprefix: str | float | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    title: _go.carpet.aaxis.Title | CarpetAaxisTitleDict | str | float | None
    type: Literal["-", "linear", "date", "category"] | None


CarpetAaxisTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


CarpetAaxisTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class CarpetAaxisTitleDict(TypedDict, total=False):
    font: _go.carpet.aaxis.title.Font | CarpetAaxisTitleFontDict | None
    offset: SupportsFloat | None
    text: str | float | None


CarpetAaxisTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class CarpetBaxisDict(TypedDict, total=False):
    arraydtick: int | None
    arraytick0: int | None
    autorange: Literal[True, False, "reversed"] | None
    autotypenumbers: Literal["convert types", "strict"] | None
    categoryarray: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    categoryorder: (
        Literal["trace", "category ascending", "category descending", "array"] | None
    )
    cheatertype: Literal["index", "value"] | None
    color: Color | None
    dtick: SupportsFloat | None
    endline: bool | None
    endlinecolor: Color | None
    endlinewidth: SupportsFloat | None
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    fixedrange: bool | None
    gridcolor: Color | None
    griddash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    gridwidth: SupportsFloat | None
    labelalias: Any
    labelpadding: int | None
    labelprefix: str | float | None
    labelsuffix: str | float | None
    linecolor: Color | None
    linewidth: SupportsFloat | None
    minexponent: SupportsFloat | None
    minorgridcolor: Color | None
    minorgridcount: int | None
    minorgriddash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    minorgridwidth: SupportsFloat | None
    nticks: int | None
    range: ArrayLike[Any] | None
    rangemode: Literal["normal", "tozero", "nonnegative"] | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showgrid: bool | None
    showline: bool | None
    showticklabels: Literal["start", "end", "both", "none"] | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    smoothing: SupportsFloat | None
    startline: bool | None
    startlinecolor: Color | None
    startlinewidth: SupportsFloat | None
    tick0: SupportsFloat | None
    tickangle: SupportsFloat | None
    tickfont: _go.carpet.baxis.Tickfont | CarpetBaxisTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.carpet.baxis.Tickformatstop | CarpetBaxisTickformatstopDict | None
    )
    tickformatstops: (
        Sequence[_go.carpet.baxis.Tickformatstop | CarpetBaxisTickformatstopDict] | None
    )
    tickmode: Literal["linear", "array"] | None
    tickprefix: str | float | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    title: _go.carpet.baxis.Title | CarpetBaxisTitleDict | str | float | None
    type: Literal["-", "linear", "date", "category"] | None


CarpetBaxisTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


CarpetBaxisTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class CarpetBaxisTitleDict(TypedDict, total=False):
    font: _go.carpet.baxis.title.Font | CarpetBaxisTitleFontDict | None
    offset: SupportsFloat | None
    text: str | float | None


CarpetBaxisTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class CarpetDict(TypedDict, total=False):
    type: Literal["carpet"]
    a0: SupportsFloat | None
    a: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    aaxis: _go.carpet.Aaxis | CarpetAaxisDict | None
    b0: SupportsFloat | None
    b: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    baxis: _go.carpet.Baxis | CarpetBaxisDict | None
    carpet: str | float | None
    cheaterslope: SupportsFloat | None
    color: Color | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    da: SupportsFloat | None
    db: SupportsFloat | None
    font: _go.carpet.Font | CarpetFontDict | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgrouptitle: _go.carpet.Legendgrouptitle | CarpetLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yaxis: str | None
    zorder: int | None


CarpetFontDict: TypeAlias = BarLegendgrouptitleFontDict


class CarpetLegendgrouptitleDict(TypedDict, total=False):
    font: _go.carpet.legendgrouptitle.Font | CarpetLegendgrouptitleFontDict | None
    text: str | float | None


CarpetLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ChoroplethColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.choropleth.colorbar.Tickfont | ChoroplethColorBarTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.choropleth.colorbar.Tickformatstop
        | ChoroplethColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.choropleth.colorbar.Tickformatstop
            | ChoroplethColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.choropleth.colorbar.Title | ChoroplethColorBarTitleDict | str | float | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ChoroplethColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ChoroplethColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class ChoroplethColorBarTitleDict(TypedDict, total=False):
    font: _go.choropleth.colorbar.title.Font | ChoroplethColorBarTitleFontDict | None
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ChoroplethColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ChoroplethDict(TypedDict, total=False):
    type: Literal["choropleth"]
    autocolorscale: bool | None
    coloraxis: str | None
    colorbar: _go.choropleth.ColorBar | ChoroplethColorBarDict | None
    colorscale: Colorscale | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    featureidkey: str | float | None
    geo: str | None
    geojson: Any
    hoverinfo: (
        Literal["location", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["location", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.choropleth.Hoverlabel | ChoroplethHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.choropleth.Legendgrouptitle | ChoroplethLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    locationmode: Literal["ISO-3", "USA-states", "country names", "geojson-id"] | None
    locations: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    marker: _go.choropleth.Marker | ChoroplethMarkerDict | None
    meta: Any
    name: str | float | None
    reversescale: bool | None
    selected: _go.choropleth.Selected | ChoroplethSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    showscale: bool | None
    text: str | float | ArrayLike[(str | float)] | None
    uid: str | float | None
    uirevision: Any
    unselected: _go.choropleth.Unselected | ChoroplethUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zauto: bool | None
    zmax: SupportsFloat | None
    zmid: SupportsFloat | None
    zmin: SupportsFloat | None


class ChoroplethHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.choropleth.hoverlabel.Font | ChoroplethHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


ChoroplethHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class ChoroplethLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.choropleth.legendgrouptitle.Font | ChoroplethLegendgrouptitleFontDict | None
    )
    text: str | float | None


ChoroplethLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ChoroplethMarkerDict(TypedDict, total=False):
    line: _go.choropleth.marker.Line | ChoroplethMarkerLineDict | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None


class ChoroplethMarkerLineDict(TypedDict, total=False):
    color: Color | ArrayLike[Color] | None
    width: SupportsFloat | ArrayLike[SupportsFloat] | None


class ChoroplethSelectedDict(TypedDict, total=False):
    marker: _go.choropleth.selected.Marker | ChoroplethSelectedMarkerDict | None


class ChoroplethSelectedMarkerDict(TypedDict, total=False):
    opacity: SupportsFloat | None


class ChoroplethUnselectedDict(TypedDict, total=False):
    marker: _go.choropleth.unselected.Marker | ChoroplethUnselectedMarkerDict | None


ChoroplethUnselectedMarkerDict: TypeAlias = ChoroplethSelectedMarkerDict


class ChoroplethmapColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.choroplethmap.colorbar.Tickfont | ChoroplethmapColorBarTickfontDict | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.choroplethmap.colorbar.Tickformatstop
        | ChoroplethmapColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.choroplethmap.colorbar.Tickformatstop
            | ChoroplethmapColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.choroplethmap.colorbar.Title
        | ChoroplethmapColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ChoroplethmapColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ChoroplethmapColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class ChoroplethmapColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.choroplethmap.colorbar.title.Font
        | ChoroplethmapColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ChoroplethmapColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ChoroplethmapDict(TypedDict, total=False):
    type: Literal["choroplethmap"]
    autocolorscale: bool | None
    below: str | float | None
    coloraxis: str | None
    colorbar: _go.choroplethmap.ColorBar | ChoroplethmapColorBarDict | None
    colorscale: Colorscale | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    featureidkey: str | float | None
    geojson: Any
    hoverinfo: (
        Literal["location", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["location", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.choroplethmap.Hoverlabel | ChoroplethmapHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.choroplethmap.Legendgrouptitle | ChoroplethmapLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    locations: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    marker: _go.choroplethmap.Marker | ChoroplethmapMarkerDict | None
    meta: Any
    name: str | float | None
    reversescale: bool | None
    selected: _go.choroplethmap.Selected | ChoroplethmapSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    showscale: bool | None
    subplot: str | None
    text: str | float | ArrayLike[(str | float)] | None
    uid: str | float | None
    uirevision: Any
    unselected: _go.choroplethmap.Unselected | ChoroplethmapUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zauto: bool | None
    zmax: SupportsFloat | None
    zmid: SupportsFloat | None
    zmin: SupportsFloat | None


class ChoroplethmapHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.choroplethmap.hoverlabel.Font | ChoroplethmapHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


ChoroplethmapHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class ChoroplethmapLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.choroplethmap.legendgrouptitle.Font
        | ChoroplethmapLegendgrouptitleFontDict
        | None
    )
    text: str | float | None


ChoroplethmapLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ChoroplethmapMarkerDict(TypedDict, total=False):
    line: _go.choroplethmap.marker.Line | ChoroplethmapMarkerLineDict | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None


ChoroplethmapMarkerLineDict: TypeAlias = ChoroplethMarkerLineDict


class ChoroplethmapSelectedDict(TypedDict, total=False):
    marker: _go.choroplethmap.selected.Marker | ChoroplethmapSelectedMarkerDict | None


ChoroplethmapSelectedMarkerDict: TypeAlias = ChoroplethSelectedMarkerDict


class ChoroplethmapUnselectedDict(TypedDict, total=False):
    marker: (
        _go.choroplethmap.unselected.Marker | ChoroplethmapUnselectedMarkerDict | None
    )


ChoroplethmapUnselectedMarkerDict: TypeAlias = ChoroplethSelectedMarkerDict


class ConeColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.cone.colorbar.Tickfont | ConeColorBarTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.cone.colorbar.Tickformatstop | ConeColorBarTickformatstopDict | None
    )
    tickformatstops: (
        Sequence[_go.cone.colorbar.Tickformatstop | ConeColorBarTickformatstopDict]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: _go.cone.colorbar.Title | ConeColorBarTitleDict | str | float | None
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ConeColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ConeColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class ConeColorBarTitleDict(TypedDict, total=False):
    font: _go.cone.colorbar.title.Font | ConeColorBarTitleFontDict | None
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ConeColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ConeDict(TypedDict, total=False):
    type: Literal["cone"]
    anchor: Literal["tip", "tail", "cm", "center"] | None
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    coloraxis: str | None
    colorbar: _go.cone.ColorBar | ConeColorBarDict | None
    colorscale: Colorscale | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    hoverinfo: (
        Literal[
            "x", "y", "z", "u", "v", "w", "norm", "text", "name", "all", "none", "skip"
        ]
        | str
        | ArrayLike[
            (
                Literal[
                    "x",
                    "y",
                    "z",
                    "u",
                    "v",
                    "w",
                    "norm",
                    "text",
                    "name",
                    "all",
                    "none",
                    "skip",
                ]
                | str
            )
        ]
        | None
    )
    hoverlabel: _go.cone.Hoverlabel | ConeHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: _go.cone.Legendgrouptitle | ConeLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    lighting: _go.cone.Lighting | ConeLightingDict | None
    lightposition: _go.cone.Lightposition | ConeLightpositionDict | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    reversescale: bool | None
    scene: str | None
    showlegend: bool | None
    showscale: bool | None
    sizemode: Literal["scaled", "absolute", "raw"] | None
    sizeref: SupportsFloat | None
    text: str | float | ArrayLike[(str | float)] | None
    u: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    uhoverformat: str | float | None
    uid: str | float | None
    uirevision: Any
    v: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    vhoverformat: str | float | None
    visible: Literal[True, False, "legendonly"] | None
    w: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    whoverformat: str | float | None
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xhoverformat: str | float | None
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yhoverformat: str | float | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zhoverformat: str | float | None


class ConeHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.cone.hoverlabel.Font | ConeHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


ConeHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class ConeLegendgrouptitleDict(TypedDict, total=False):
    font: _go.cone.legendgrouptitle.Font | ConeLegendgrouptitleFontDict | None
    text: str | float | None


ConeLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ConeLightingDict(TypedDict, total=False):
    ambient: SupportsFloat | None
    diffuse: SupportsFloat | None
    facenormalsepsilon: SupportsFloat | None
    fresnel: SupportsFloat | None
    roughness: SupportsFloat | None
    specular: SupportsFloat | None
    vertexnormalsepsilon: SupportsFloat | None


class ConeLightpositionDict(TypedDict, total=False):
    x: SupportsFloat | None
    y: SupportsFloat | None
    z: SupportsFloat | None


class ContourColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.contour.colorbar.Tickfont | ContourColorBarTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.contour.colorbar.Tickformatstop | ContourColorBarTickformatstopDict | None
    )
    tickformatstops: (
        Sequence[
            _go.contour.colorbar.Tickformatstop | ContourColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: _go.contour.colorbar.Title | ContourColorBarTitleDict | str | float | None
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ContourColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ContourColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class ContourColorBarTitleDict(TypedDict, total=False):
    font: _go.contour.colorbar.title.Font | ContourColorBarTitleFontDict | None
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ContourColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ContourContoursDict(TypedDict, total=False):
    coloring: Literal["fill", "heatmap", "lines", "none"] | None
    end: SupportsFloat | None
    labelfont: _go.contour.contours.Labelfont | ContourContoursLabelfontDict | None
    labelformat: str | float | None
    operation: (
        Literal[
            "=", "<", ">=", ">", "<=", "[]", "()", "[)", "(]", "][", ")(", "](", ")["
        ]
        | None
    )
    showlabels: bool | None
    showlines: bool | None
    size: SupportsFloat | None
    start: SupportsFloat | None
    type: Literal["levels", "constraint"] | None
    value: Any


ContourContoursLabelfontDict: TypeAlias = BarLegendgrouptitleFontDict


class ContourDict(TypedDict, total=False):
    type: Literal["contour"]
    autocolorscale: bool | None
    autocontour: bool | None
    coloraxis: str | None
    colorbar: _go.contour.ColorBar | ContourColorBarDict | None
    colorscale: Colorscale | None
    connectgaps: bool | None
    contours: _go.contour.Contours | ContourContoursDict | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    dx: SupportsFloat | None
    dy: SupportsFloat | None
    fillcolor: Color | SupportsFloat | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.contour.Hoverlabel | ContourHoverlabelDict | None
    hoverongaps: bool | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: _go.contour.Legendgrouptitle | ContourLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.contour.Line | ContourLineDict | None
    meta: Any
    name: str | float | None
    ncontours: int | None
    opacity: SupportsFloat | None
    reversescale: bool | None
    showlegend: bool | None
    showscale: bool | None
    text: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    textfont: _go.contour.Textfont | ContourTextfontDict | None
    texttemplate: str | float | None
    texttemplatefallback: Any
    transpose: bool | None
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None
    x0: Any
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    xcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    xhoverformat: str | float | None
    xperiod0: Any
    xperiod: Any
    xperiodalignment: Literal["start", "middle", "end"] | None
    xtype: Literal["array", "scaled"] | None
    y0: Any
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yaxis: str | None
    ycalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    yhoverformat: str | float | None
    yperiod0: Any
    yperiod: Any
    yperiodalignment: Literal["start", "middle", "end"] | None
    ytype: Literal["array", "scaled"] | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zauto: bool | None
    zhoverformat: str | float | None
    zmax: SupportsFloat | None
    zmid: SupportsFloat | None
    zmin: SupportsFloat | None
    zorder: int | None


class ContourHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.contour.hoverlabel.Font | ContourHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


ContourHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class ContourLegendgrouptitleDict(TypedDict, total=False):
    font: _go.contour.legendgrouptitle.Font | ContourLegendgrouptitleFontDict | None
    text: str | float | None


ContourLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ContourLineDict(TypedDict, total=False):
    color: Color | None
    dash: Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    smoothing: SupportsFloat | None
    width: SupportsFloat | None


ContourTextfontDict: TypeAlias = BarLegendgrouptitleFontDict


class ContourcarpetColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.contourcarpet.colorbar.Tickfont | ContourcarpetColorBarTickfontDict | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.contourcarpet.colorbar.Tickformatstop
        | ContourcarpetColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.contourcarpet.colorbar.Tickformatstop
            | ContourcarpetColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.contourcarpet.colorbar.Title
        | ContourcarpetColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ContourcarpetColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ContourcarpetColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class ContourcarpetColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.contourcarpet.colorbar.title.Font
        | ContourcarpetColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ContourcarpetColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ContourcarpetContoursDict(TypedDict, total=False):
    coloring: Literal["fill", "lines", "none"] | None
    end: SupportsFloat | None
    labelfont: (
        _go.contourcarpet.contours.Labelfont | ContourcarpetContoursLabelfontDict | None
    )
    labelformat: str | float | None
    operation: (
        Literal[
            "=", "<", ">=", ">", "<=", "[]", "()", "[)", "(]", "][", ")(", "](", ")["
        ]
        | None
    )
    showlabels: bool | None
    showlines: bool | None
    size: SupportsFloat | None
    start: SupportsFloat | None
    type: Literal["levels", "constraint"] | None
    value: Any


ContourcarpetContoursLabelfontDict: TypeAlias = BarLegendgrouptitleFontDict


class ContourcarpetDict(TypedDict, total=False):
    type: Literal["contourcarpet"]
    a0: Any
    a: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    atype: Literal["array", "scaled"] | None
    autocolorscale: bool | None
    autocontour: bool | None
    b0: Any
    b: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    btype: Literal["array", "scaled"] | None
    carpet: str | float | None
    coloraxis: str | None
    colorbar: _go.contourcarpet.ColorBar | ContourcarpetColorBarDict | None
    colorscale: Colorscale | None
    contours: _go.contourcarpet.Contours | ContourcarpetContoursDict | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    da: SupportsFloat | None
    db: SupportsFloat | None
    fillcolor: Color | SupportsFloat | None
    hovertext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.contourcarpet.Legendgrouptitle | ContourcarpetLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.contourcarpet.Line | ContourcarpetLineDict | None
    meta: Any
    name: str | float | None
    ncontours: int | None
    opacity: SupportsFloat | None
    reversescale: bool | None
    showlegend: bool | None
    showscale: bool | None
    text: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    transpose: bool | None
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None
    xaxis: str | None
    yaxis: str | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zauto: bool | None
    zmax: SupportsFloat | None
    zmid: SupportsFloat | None
    zmin: SupportsFloat | None
    zorder: int | None


class ContourcarpetLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.contourcarpet.legendgrouptitle.Font
        | ContourcarpetLegendgrouptitleFontDict
        | None
    )
    text: str | float | None


ContourcarpetLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


ContourcarpetLineDict: TypeAlias = ContourLineDict


class DensitymapColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.densitymap.colorbar.Tickfont | DensitymapColorBarTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.densitymap.colorbar.Tickformatstop
        | DensitymapColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.densitymap.colorbar.Tickformatstop
            | DensitymapColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.densitymap.colorbar.Title | DensitymapColorBarTitleDict | str | float | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


DensitymapColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


DensitymapColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class DensitymapColorBarTitleDict(TypedDict, total=False):
    font: _go.densitymap.colorbar.title.Font | DensitymapColorBarTitleFontDict | None
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


DensitymapColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class DensitymapDict(TypedDict, total=False):
    type: Literal["densitymap"]
    autocolorscale: bool | None
    below: str | float | None
    coloraxis: str | None
    colorbar: _go.densitymap.ColorBar | DensitymapColorBarDict | None
    colorscale: Colorscale | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    hoverinfo: (
        Literal["lon", "lat", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["lon", "lat", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.densitymap.Hoverlabel | DensitymapHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    lat: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.densitymap.Legendgrouptitle | DensitymapLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    lon: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    radius: SupportsFloat | ArrayLike[SupportsFloat] | None
    reversescale: bool | None
    showlegend: bool | None
    showscale: bool | None
    subplot: str | None
    text: str | float | ArrayLike[(str | float)] | None
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zauto: bool | None
    zmax: SupportsFloat | None
    zmid: SupportsFloat | None
    zmin: SupportsFloat | None


class DensitymapHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.densitymap.hoverlabel.Font | DensitymapHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


DensitymapHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class DensitymapLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.densitymap.legendgrouptitle.Font | DensitymapLegendgrouptitleFontDict | None
    )
    text: str | float | None


DensitymapLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class FrameDict(TypedDict, total=False):
    baseframe: str | float | None
    data: Sequence[Trace | TraceDict]
    group: str | float | None
    layout: _go.Layout | LayoutDict
    name: str | float | None
    traces: Any


class FunnelConnectorDict(TypedDict, total=False):
    fillcolor: Color | None
    line: _go.funnel.connector.Line | FunnelConnectorLineDict | None
    visible: bool | None


class FunnelConnectorLineDict(TypedDict, total=False):
    color: Color | None
    dash: Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    width: SupportsFloat | None


class FunnelDict(TypedDict, total=False):
    type: Literal["funnel"]
    alignmentgroup: str | float | None
    cliponaxis: bool | None
    connector: _go.funnel.Connector | FunnelConnectorDict | None
    constraintext: Literal["inside", "outside", "both", "none"] | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    dx: SupportsFloat | None
    dy: SupportsFloat | None
    hoverinfo: (
        Literal[
            "name",
            "x",
            "y",
            "text",
            "percent initial",
            "percent previous",
            "percent total",
            "all",
            "none",
            "skip",
        ]
        | str
        | ArrayLike[
            (
                Literal[
                    "name",
                    "x",
                    "y",
                    "text",
                    "percent initial",
                    "percent previous",
                    "percent total",
                    "all",
                    "none",
                    "skip",
                ]
                | str
            )
        ]
        | None
    )
    hoverlabel: _go.funnel.Hoverlabel | FunnelHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    insidetextanchor: Literal["end", "middle", "start"] | None
    insidetextfont: _go.funnel.Insidetextfont | FunnelInsidetextfontDict | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: _go.funnel.Legendgrouptitle | FunnelLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    marker: _go.funnel.Marker | FunnelMarkerDict | None
    meta: Any
    name: str | float | None
    offset: SupportsFloat | None
    offsetgroup: str | float | None
    opacity: SupportsFloat | None
    orientation: Literal["v", "h"] | None
    outsidetextfont: _go.funnel.Outsidetextfont | FunnelOutsidetextfontDict | None
    selectedpoints: Any
    showlegend: bool | None
    text: str | float | ArrayLike[(str | float)] | None
    textangle: SupportsFloat | None
    textfont: _go.funnel.Textfont | FunnelTextfontDict | None
    textinfo: (
        Literal[
            "label",
            "text",
            "percent initial",
            "percent previous",
            "percent total",
            "value",
            "none",
        ]
        | str
        | None
    )
    textposition: (
        Literal["inside", "outside", "auto", "none"]
        | ArrayLike[Literal["inside", "outside", "auto", "none"]]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None
    width: SupportsFloat | None
    x0: Any
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    xhoverformat: str | float | None
    xperiod0: Any
    xperiod: Any
    xperiodalignment: Literal["start", "middle", "end"] | None
    y0: Any
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yaxis: str | None
    yhoverformat: str | float | None
    yperiod0: Any
    yperiod: Any
    yperiodalignment: Literal["start", "middle", "end"] | None
    zorder: int | None


class FunnelHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.funnel.hoverlabel.Font | FunnelHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


FunnelHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


FunnelInsidetextfontDict: TypeAlias = BarHoverlabelFontDict


class FunnelLegendgrouptitleDict(TypedDict, total=False):
    font: _go.funnel.legendgrouptitle.Font | FunnelLegendgrouptitleFontDict | None
    text: str | float | None


FunnelLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class FunnelMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.funnel.marker.colorbar.Tickfont | FunnelMarkerColorBarTickfontDict | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.funnel.marker.colorbar.Tickformatstop
        | FunnelMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.funnel.marker.colorbar.Tickformatstop
            | FunnelMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.funnel.marker.colorbar.Title
        | FunnelMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


FunnelMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


FunnelMarkerColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class FunnelMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.funnel.marker.colorbar.title.Font | FunnelMarkerColorBarTitleFontDict | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


FunnelMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class FunnelMarkerDict(TypedDict, total=False):
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.funnel.marker.ColorBar | FunnelMarkerColorBarDict | None
    colorscale: Colorscale | None
    line: _go.funnel.marker.Line | FunnelMarkerLineDict | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None
    reversescale: bool | None
    showscale: bool | None


FunnelMarkerLineDict: TypeAlias = BarMarkerLineDict


FunnelOutsidetextfontDict: TypeAlias = BarHoverlabelFontDict


FunnelTextfontDict: TypeAlias = BarHoverlabelFontDict


class FunnelareaDict(TypedDict, total=False):
    type: Literal["funnelarea"]
    aspectratio: SupportsFloat | None
    baseratio: SupportsFloat | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    dlabel: SupportsFloat | None
    domain: _go.funnelarea.Domain | FunnelareaDomainDict | None
    hoverinfo: (
        Literal["label", "text", "value", "percent", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (
                Literal[
                    "label", "text", "value", "percent", "name", "all", "none", "skip"
                ]
                | str
            )
        ]
        | None
    )
    hoverlabel: _go.funnelarea.Hoverlabel | FunnelareaHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    insidetextfont: _go.funnelarea.Insidetextfont | FunnelareaInsidetextfontDict | None
    label0: SupportsFloat | None
    labels: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.funnelarea.Legendgrouptitle | FunnelareaLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    marker: _go.funnelarea.Marker | FunnelareaMarkerDict | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    scalegroup: str | float | None
    showlegend: bool | None
    text: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    textfont: _go.funnelarea.Textfont | FunnelareaTextfontDict | None
    textinfo: Literal["label", "text", "value", "percent", "none"] | str | None
    textposition: (
        Literal["inside", "none"] | ArrayLike[Literal["inside", "none"]] | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    title: _go.funnelarea.Title | FunnelareaTitleDict | str | float | None
    uid: str | float | None
    uirevision: Any
    values: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    visible: Literal[True, False, "legendonly"] | None


class FunnelareaDomainDict(TypedDict, total=False):
    column: int | None
    row: int | None
    x: ArrayLike[SupportsFloat] | None
    y: ArrayLike[SupportsFloat] | None


class FunnelareaHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.funnelarea.hoverlabel.Font | FunnelareaHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


FunnelareaHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


FunnelareaInsidetextfontDict: TypeAlias = BarHoverlabelFontDict


class FunnelareaLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.funnelarea.legendgrouptitle.Font | FunnelareaLegendgrouptitleFontDict | None
    )
    text: str | float | None


FunnelareaLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class FunnelareaMarkerDict(TypedDict, total=False):
    colors: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    line: _go.funnelarea.marker.Line | FunnelareaMarkerLineDict | None
    pattern: _go.funnelarea.marker.Pattern | FunnelareaMarkerPatternDict | None


FunnelareaMarkerLineDict: TypeAlias = ChoroplethMarkerLineDict


FunnelareaMarkerPatternDict: TypeAlias = BarMarkerPatternDict


FunnelareaTextfontDict: TypeAlias = BarHoverlabelFontDict


class FunnelareaTitleDict(TypedDict, total=False):
    font: _go.funnelarea.title.Font | FunnelareaTitleFontDict | None
    position: Literal["top left", "top center", "top right"] | None
    text: str | float | None


FunnelareaTitleFontDict: TypeAlias = BarHoverlabelFontDict


class HeatmapColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.heatmap.colorbar.Tickfont | HeatmapColorBarTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.heatmap.colorbar.Tickformatstop | HeatmapColorBarTickformatstopDict | None
    )
    tickformatstops: (
        Sequence[
            _go.heatmap.colorbar.Tickformatstop | HeatmapColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: _go.heatmap.colorbar.Title | HeatmapColorBarTitleDict | str | float | None
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


HeatmapColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


HeatmapColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class HeatmapColorBarTitleDict(TypedDict, total=False):
    font: _go.heatmap.colorbar.title.Font | HeatmapColorBarTitleFontDict | None
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


HeatmapColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class HeatmapDict(TypedDict, total=False):
    type: Literal["heatmap"]
    autocolorscale: bool | None
    coloraxis: str | None
    colorbar: _go.heatmap.ColorBar | HeatmapColorBarDict | None
    colorscale: Colorscale | None
    connectgaps: bool | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    dx: SupportsFloat | None
    dy: SupportsFloat | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.heatmap.Hoverlabel | HeatmapHoverlabelDict | None
    hoverongaps: bool | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: _go.heatmap.Legendgrouptitle | HeatmapLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    reversescale: bool | None
    showlegend: bool | None
    showscale: bool | None
    text: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    textfont: _go.heatmap.Textfont | HeatmapTextfontDict | None
    texttemplate: str | float | None
    texttemplatefallback: Any
    transpose: bool | None
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None
    x0: Any
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    xcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    xgap: SupportsFloat | None
    xhoverformat: str | float | None
    xperiod0: Any
    xperiod: Any
    xperiodalignment: Literal["start", "middle", "end"] | None
    xtype: Literal["array", "scaled"] | None
    y0: Any
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yaxis: str | None
    ycalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    ygap: SupportsFloat | None
    yhoverformat: str | float | None
    yperiod0: Any
    yperiod: Any
    yperiodalignment: Literal["start", "middle", "end"] | None
    ytype: Literal["array", "scaled"] | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zauto: bool | None
    zhoverformat: str | float | None
    zmax: SupportsFloat | None
    zmid: SupportsFloat | None
    zmin: SupportsFloat | None
    zorder: int | None
    zsmooth: Literal["fast", "best", False] | None


class HeatmapHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.heatmap.hoverlabel.Font | HeatmapHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


HeatmapHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class HeatmapLegendgrouptitleDict(TypedDict, total=False):
    font: _go.heatmap.legendgrouptitle.Font | HeatmapLegendgrouptitleFontDict | None
    text: str | float | None


HeatmapLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


HeatmapTextfontDict: TypeAlias = BarLegendgrouptitleFontDict


class Histogram2dColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.histogram2d.colorbar.Tickfont | Histogram2dColorBarTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.histogram2d.colorbar.Tickformatstop
        | Histogram2dColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.histogram2d.colorbar.Tickformatstop
            | Histogram2dColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.histogram2d.colorbar.Title
        | Histogram2dColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


Histogram2dColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


Histogram2dColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class Histogram2dColorBarTitleDict(TypedDict, total=False):
    font: _go.histogram2d.colorbar.title.Font | Histogram2dColorBarTitleFontDict | None
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


Histogram2dColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class Histogram2dContourColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.histogram2dcontour.colorbar.Tickfont
        | Histogram2dContourColorBarTickfontDict
        | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.histogram2dcontour.colorbar.Tickformatstop
        | Histogram2dContourColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.histogram2dcontour.colorbar.Tickformatstop
            | Histogram2dContourColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.histogram2dcontour.colorbar.Title
        | Histogram2dContourColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


Histogram2dContourColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


Histogram2dContourColorBarTickformatstopDict: TypeAlias = (
    BarMarkerColorBarTickformatstopDict
)


class Histogram2dContourColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.histogram2dcontour.colorbar.title.Font
        | Histogram2dContourColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


Histogram2dContourColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class Histogram2dContourContoursDict(TypedDict, total=False):
    coloring: Literal["fill", "heatmap", "lines", "none"] | None
    end: SupportsFloat | None
    labelfont: (
        _go.histogram2dcontour.contours.Labelfont
        | Histogram2dContourContoursLabelfontDict
        | None
    )
    labelformat: str | float | None
    operation: (
        Literal[
            "=", "<", ">=", ">", "<=", "[]", "()", "[)", "(]", "][", ")(", "](", ")["
        ]
        | None
    )
    showlabels: bool | None
    showlines: bool | None
    size: SupportsFloat | None
    start: SupportsFloat | None
    type: Literal["levels", "constraint"] | None
    value: Any


Histogram2dContourContoursLabelfontDict: TypeAlias = BarLegendgrouptitleFontDict


class Histogram2dContourDict(TypedDict, total=False):
    type: Literal["histogram2dcontour"]
    autobinx: bool | None
    autobiny: bool | None
    autocolorscale: bool | None
    autocontour: bool | None
    bingroup: str | float | None
    coloraxis: str | None
    colorbar: _go.histogram2dcontour.ColorBar | Histogram2dContourColorBarDict | None
    colorscale: Colorscale | None
    contours: _go.histogram2dcontour.Contours | Histogram2dContourContoursDict | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    histfunc: Literal["count", "sum", "avg", "min", "max"] | None
    histnorm: (
        Literal["", "percent", "probability", "density", "probability density"] | None
    )
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: (
        _go.histogram2dcontour.Hoverlabel | Histogram2dContourHoverlabelDict | None
    )
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.histogram2dcontour.Legendgrouptitle
        | Histogram2dContourLegendgrouptitleDict
        | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.histogram2dcontour.Line | Histogram2dContourLineDict | None
    marker: _go.histogram2dcontour.Marker | Histogram2dContourMarkerDict | None
    meta: Any
    name: str | float | None
    nbinsx: int | None
    nbinsy: int | None
    ncontours: int | None
    opacity: SupportsFloat | None
    reversescale: bool | None
    showlegend: bool | None
    showscale: bool | None
    textfont: _go.histogram2dcontour.Textfont | Histogram2dContourTextfontDict | None
    texttemplate: str | float | None
    texttemplatefallback: Any
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    xbingroup: str | float | None
    xbins: _go.histogram2dcontour.XBins | Histogram2dContourXBinsDict | None
    xcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    xhoverformat: str | float | None
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yaxis: str | None
    ybingroup: str | float | None
    ybins: _go.histogram2dcontour.YBins | Histogram2dContourYBinsDict | None
    ycalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    yhoverformat: str | float | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zauto: bool | None
    zhoverformat: str | float | None
    zmax: SupportsFloat | None
    zmid: SupportsFloat | None
    zmin: SupportsFloat | None


class Histogram2dContourHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: (
        _go.histogram2dcontour.hoverlabel.Font
        | Histogram2dContourHoverlabelFontDict
        | None
    )
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


Histogram2dContourHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class Histogram2dContourLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.histogram2dcontour.legendgrouptitle.Font
        | Histogram2dContourLegendgrouptitleFontDict
        | None
    )
    text: str | float | None


Histogram2dContourLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


Histogram2dContourLineDict: TypeAlias = ContourLineDict


class Histogram2dContourMarkerDict(TypedDict, total=False):
    color: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None


Histogram2dContourTextfontDict: TypeAlias = BarLegendgrouptitleFontDict


class Histogram2dContourXBinsDict(TypedDict, total=False):
    end: Any
    size: Any
    start: Any


Histogram2dContourYBinsDict: TypeAlias = Histogram2dContourXBinsDict


class Histogram2dDict(TypedDict, total=False):
    type: Literal["histogram2d"]
    autobinx: bool | None
    autobiny: bool | None
    autocolorscale: bool | None
    bingroup: str | float | None
    coloraxis: str | None
    colorbar: _go.histogram2d.ColorBar | Histogram2dColorBarDict | None
    colorscale: Colorscale | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    histfunc: Literal["count", "sum", "avg", "min", "max"] | None
    histnorm: (
        Literal["", "percent", "probability", "density", "probability density"] | None
    )
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.histogram2d.Hoverlabel | Histogram2dHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.histogram2d.Legendgrouptitle | Histogram2dLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    marker: _go.histogram2d.Marker | Histogram2dMarkerDict | None
    meta: Any
    name: str | float | None
    nbinsx: int | None
    nbinsy: int | None
    opacity: SupportsFloat | None
    reversescale: bool | None
    showlegend: bool | None
    showscale: bool | None
    textfont: _go.histogram2d.Textfont | Histogram2dTextfontDict | None
    texttemplate: str | float | None
    texttemplatefallback: Any
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    xbingroup: str | float | None
    xbins: _go.histogram2d.XBins | Histogram2dXBinsDict | None
    xcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    xgap: SupportsFloat | None
    xhoverformat: str | float | None
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yaxis: str | None
    ybingroup: str | float | None
    ybins: _go.histogram2d.YBins | Histogram2dYBinsDict | None
    ycalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    ygap: SupportsFloat | None
    yhoverformat: str | float | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zauto: bool | None
    zhoverformat: str | float | None
    zmax: SupportsFloat | None
    zmid: SupportsFloat | None
    zmin: SupportsFloat | None
    zsmooth: Literal["fast", "best", False] | None


class Histogram2dHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.histogram2d.hoverlabel.Font | Histogram2dHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


Histogram2dHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class Histogram2dLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.histogram2d.legendgrouptitle.Font
        | Histogram2dLegendgrouptitleFontDict
        | None
    )
    text: str | float | None


Histogram2dLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


Histogram2dMarkerDict: TypeAlias = Histogram2dContourMarkerDict


Histogram2dTextfontDict: TypeAlias = BarLegendgrouptitleFontDict


Histogram2dXBinsDict: TypeAlias = Histogram2dContourXBinsDict


Histogram2dYBinsDict: TypeAlias = Histogram2dContourXBinsDict


class HistogramCumulativeDict(TypedDict, total=False):
    currentbin: Literal["include", "exclude", "half"] | None
    direction: Literal["increasing", "decreasing"] | None
    enabled: bool | None


class HistogramDict(TypedDict, total=False):
    type: Literal["histogram"]
    alignmentgroup: str | float | None
    autobinx: bool | None
    autobiny: bool | None
    bingroup: str | float | None
    cliponaxis: bool | None
    constraintext: Literal["inside", "outside", "both", "none"] | None
    cumulative: _go.histogram.Cumulative | HistogramCumulativeDict | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    error_x: _go.histogram.ErrorX | HistogramErrorXDict | None
    error_y: _go.histogram.ErrorY | HistogramErrorYDict | None
    histfunc: Literal["count", "sum", "avg", "min", "max"] | None
    histnorm: (
        Literal["", "percent", "probability", "density", "probability density"] | None
    )
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.histogram.Hoverlabel | HistogramHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    insidetextanchor: Literal["end", "middle", "start"] | None
    insidetextfont: _go.histogram.Insidetextfont | HistogramInsidetextfontDict | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.histogram.Legendgrouptitle | HistogramLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    marker: _go.histogram.Marker | HistogramMarkerDict | None
    meta: Any
    name: str | float | None
    nbinsx: int | None
    nbinsy: int | None
    offsetgroup: str | float | None
    opacity: SupportsFloat | None
    orientation: Literal["v", "h"] | None
    outsidetextfont: _go.histogram.Outsidetextfont | HistogramOutsidetextfontDict | None
    selected: _go.histogram.Selected | HistogramSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    text: str | float | ArrayLike[(str | float)] | None
    textangle: SupportsFloat | None
    textfont: _go.histogram.Textfont | HistogramTextfontDict | None
    textposition: Literal["inside", "outside", "auto", "none"] | None
    texttemplate: str | float | None
    texttemplatefallback: Any
    uid: str | float | None
    uirevision: Any
    unselected: _go.histogram.Unselected | HistogramUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    xbins: _go.histogram.XBins | HistogramXBinsDict | None
    xcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    xhoverformat: str | float | None
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yaxis: str | None
    ybins: _go.histogram.YBins | HistogramYBinsDict | None
    ycalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    yhoverformat: str | float | None
    zorder: int | None


HistogramErrorXDict: TypeAlias = BarErrorXDict


HistogramErrorYDict: TypeAlias = BarErrorYDict


class HistogramHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.histogram.hoverlabel.Font | HistogramHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


HistogramHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


HistogramInsidetextfontDict: TypeAlias = BarLegendgrouptitleFontDict


class HistogramLegendgrouptitleDict(TypedDict, total=False):
    font: _go.histogram.legendgrouptitle.Font | HistogramLegendgrouptitleFontDict | None
    text: str | float | None


HistogramLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class HistogramMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.histogram.marker.colorbar.Tickfont
        | HistogramMarkerColorBarTickfontDict
        | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.histogram.marker.colorbar.Tickformatstop
        | HistogramMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.histogram.marker.colorbar.Tickformatstop
            | HistogramMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.histogram.marker.colorbar.Title
        | HistogramMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


HistogramMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


HistogramMarkerColorBarTickformatstopDict: TypeAlias = (
    BarMarkerColorBarTickformatstopDict
)


class HistogramMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.histogram.marker.colorbar.title.Font
        | HistogramMarkerColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


HistogramMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class HistogramMarkerDict(TypedDict, total=False):
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.histogram.marker.ColorBar | HistogramMarkerColorBarDict | None
    colorscale: Colorscale | None
    cornerradius: Any
    line: _go.histogram.marker.Line | HistogramMarkerLineDict | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None
    pattern: _go.histogram.marker.Pattern | HistogramMarkerPatternDict | None
    reversescale: bool | None
    showscale: bool | None


HistogramMarkerLineDict: TypeAlias = BarMarkerLineDict


HistogramMarkerPatternDict: TypeAlias = BarMarkerPatternDict


HistogramOutsidetextfontDict: TypeAlias = BarLegendgrouptitleFontDict


class HistogramSelectedDict(TypedDict, total=False):
    marker: _go.histogram.selected.Marker | HistogramSelectedMarkerDict | None
    textfont: _go.histogram.selected.Textfont | HistogramSelectedTextfontDict | None


HistogramSelectedMarkerDict: TypeAlias = BarSelectedMarkerDict


HistogramSelectedTextfontDict: TypeAlias = BarSelectedTextfontDict


HistogramTextfontDict: TypeAlias = BarLegendgrouptitleFontDict


class HistogramUnselectedDict(TypedDict, total=False):
    marker: _go.histogram.unselected.Marker | HistogramUnselectedMarkerDict | None
    textfont: _go.histogram.unselected.Textfont | HistogramUnselectedTextfontDict | None


HistogramUnselectedMarkerDict: TypeAlias = BarSelectedMarkerDict


HistogramUnselectedTextfontDict: TypeAlias = BarSelectedTextfontDict


HistogramXBinsDict: TypeAlias = Histogram2dContourXBinsDict


HistogramYBinsDict: TypeAlias = Histogram2dContourXBinsDict


class IcicleDict(TypedDict, total=False):
    type: Literal["icicle"]
    branchvalues: Literal["remainder", "total"] | None
    count: Literal["branches", "leaves"] | str | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    domain: _go.icicle.Domain | IcicleDomainDict | None
    hoverinfo: (
        Literal[
            "label",
            "text",
            "value",
            "name",
            "current path",
            "percent root",
            "percent entry",
            "percent parent",
            "all",
            "none",
            "skip",
        ]
        | str
        | ArrayLike[
            (
                Literal[
                    "label",
                    "text",
                    "value",
                    "name",
                    "current path",
                    "percent root",
                    "percent entry",
                    "percent parent",
                    "all",
                    "none",
                    "skip",
                ]
                | str
            )
        ]
        | None
    )
    hoverlabel: _go.icicle.Hoverlabel | IcicleHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    insidetextfont: _go.icicle.Insidetextfont | IcicleInsidetextfontDict | None
    labels: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    leaf: _go.icicle.Leaf | IcicleLeafDict | None
    legend: str | None
    legendgrouptitle: _go.icicle.Legendgrouptitle | IcicleLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    level: Any
    marker: _go.icicle.Marker | IcicleMarkerDict | None
    maxdepth: int | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    outsidetextfont: _go.icicle.Outsidetextfont | IcicleOutsidetextfontDict | None
    parents: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    pathbar: _go.icicle.Pathbar | IciclePathbarDict | None
    root: _go.icicle.Root | IcicleRootDict | None
    sort: bool | None
    text: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    textfont: _go.icicle.Textfont | IcicleTextfontDict | None
    textinfo: (
        Literal[
            "label",
            "text",
            "value",
            "current path",
            "percent root",
            "percent entry",
            "percent parent",
            "none",
        ]
        | str
        | None
    )
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
        ]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    tiling: _go.icicle.Tiling | IcicleTilingDict | None
    uid: str | float | None
    uirevision: Any
    values: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    visible: Literal[True, False, "legendonly"] | None


IcicleDomainDict: TypeAlias = FunnelareaDomainDict


class IcicleHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.icicle.hoverlabel.Font | IcicleHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


IcicleHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


IcicleInsidetextfontDict: TypeAlias = BarHoverlabelFontDict


IcicleLeafDict: TypeAlias = ChoroplethSelectedMarkerDict


class IcicleLegendgrouptitleDict(TypedDict, total=False):
    font: _go.icicle.legendgrouptitle.Font | IcicleLegendgrouptitleFontDict | None
    text: str | float | None


IcicleLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class IcicleMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.icicle.marker.colorbar.Tickfont | IcicleMarkerColorBarTickfontDict | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.icicle.marker.colorbar.Tickformatstop
        | IcicleMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.icicle.marker.colorbar.Tickformatstop
            | IcicleMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.icicle.marker.colorbar.Title
        | IcicleMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


IcicleMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


IcicleMarkerColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class IcicleMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.icicle.marker.colorbar.title.Font | IcicleMarkerColorBarTitleFontDict | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


IcicleMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class IcicleMarkerDict(TypedDict, total=False):
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    coloraxis: str | None
    colorbar: _go.icicle.marker.ColorBar | IcicleMarkerColorBarDict | None
    colors: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    colorscale: Colorscale | None
    line: _go.icicle.marker.Line | IcicleMarkerLineDict | None
    pattern: _go.icicle.marker.Pattern | IcicleMarkerPatternDict | None
    reversescale: bool | None
    showscale: bool | None


IcicleMarkerLineDict: TypeAlias = ChoroplethMarkerLineDict


IcicleMarkerPatternDict: TypeAlias = BarMarkerPatternDict


IcicleOutsidetextfontDict: TypeAlias = BarHoverlabelFontDict


class IciclePathbarDict(TypedDict, total=False):
    edgeshape: Literal[">", "<", "|", "/", "\\"] | None
    side: Literal["top", "bottom"] | None
    textfont: _go.icicle.pathbar.Textfont | IciclePathbarTextfontDict | None
    thickness: SupportsFloat | None
    visible: bool | None


IciclePathbarTextfontDict: TypeAlias = BarHoverlabelFontDict


IcicleRootDict: TypeAlias = BarSelectedTextfontDict


IcicleTextfontDict: TypeAlias = BarHoverlabelFontDict


class IcicleTilingDict(TypedDict, total=False):
    flip: Literal["x", "y"] | str | None
    orientation: Literal["v", "h"] | None
    pad: SupportsFloat | None


class ImageDict(TypedDict, total=False):
    type: Literal["image"]
    colormodel: Literal["rgb", "rgba", "rgba256", "hsl", "hsla"] | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    dx: SupportsFloat | None
    dy: SupportsFloat | None
    hoverinfo: (
        Literal["x", "y", "z", "color", "name", "text", "all", "none", "skip"]
        | str
        | ArrayLike[
            (
                Literal["x", "y", "z", "color", "name", "text", "all", "none", "skip"]
                | str
            )
        ]
        | None
    )
    hoverlabel: _go.image.Hoverlabel | ImageHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgrouptitle: _go.image.Legendgrouptitle | ImageLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    source: str | float | None
    text: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None
    x0: Any
    xaxis: str | None
    y0: Any
    yaxis: str | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zmax: ArrayLike[SupportsFloat] | None
    zmin: ArrayLike[SupportsFloat] | None
    zorder: int | None
    zsmooth: Literal["fast", False] | None


class ImageHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.image.hoverlabel.Font | ImageHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


ImageHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class ImageLegendgrouptitleDict(TypedDict, total=False):
    font: _go.image.legendgrouptitle.Font | ImageLegendgrouptitleFontDict | None
    text: str | float | None


ImageLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class IndicatorDeltaDecreasingDict(TypedDict, total=False):
    color: Color | None
    symbol: str | float | None


class IndicatorDeltaDict(TypedDict, total=False):
    decreasing: _go.indicator.delta.Decreasing | IndicatorDeltaDecreasingDict | None
    font: _go.indicator.delta.Font | IndicatorDeltaFontDict | None
    increasing: _go.indicator.delta.Increasing | IndicatorDeltaIncreasingDict | None
    position: Literal["top", "bottom", "left", "right"] | None
    prefix: str | float | None
    reference: SupportsFloat | None
    relative: bool | None
    suffix: str | float | None
    valueformat: str | float | None


IndicatorDeltaFontDict: TypeAlias = BarLegendgrouptitleFontDict


IndicatorDeltaIncreasingDict: TypeAlias = IndicatorDeltaDecreasingDict


class IndicatorDict(TypedDict, total=False):
    type: Literal["indicator"]
    align: Literal["left", "center", "right"] | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    delta: _go.indicator.Delta | IndicatorDeltaDict | None
    domain: _go.indicator.Domain | IndicatorDomainDict | None
    gauge: _go.indicator.Gauge | IndicatorGaugeDict | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgrouptitle: (
        _go.indicator.Legendgrouptitle | IndicatorLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    meta: Any
    mode: Literal["number", "delta", "gauge"] | str | None
    name: str | float | None
    number: _go.indicator.Number | IndicatorNumberDict | None
    title: _go.indicator.Title | IndicatorTitleDict | str | float | None
    uid: str | float | None
    uirevision: Any
    value: SupportsFloat | None
    visible: Literal[True, False, "legendonly"] | None


IndicatorDomainDict: TypeAlias = FunnelareaDomainDict


class IndicatorGaugeAxisDict(TypedDict, total=False):
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    minexponent: SupportsFloat | None
    nticks: int | None
    range: ArrayLike[SupportsFloat] | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.indicator.gauge.axis.Tickfont | IndicatorGaugeAxisTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.indicator.gauge.axis.Tickformatstop
        | IndicatorGaugeAxisTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.indicator.gauge.axis.Tickformatstop
            | IndicatorGaugeAxisTickformatstopDict
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    visible: bool | None


IndicatorGaugeAxisTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


IndicatorGaugeAxisTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class IndicatorGaugeBarDict(TypedDict, total=False):
    color: Color | None
    line: _go.indicator.gauge.bar.Line | IndicatorGaugeBarLineDict | None
    thickness: SupportsFloat | None


IndicatorGaugeBarLineDict: TypeAlias = BoxLineDict


class IndicatorGaugeDict(TypedDict, total=False):
    axis: _go.indicator.gauge.Axis | IndicatorGaugeAxisDict | None
    bar: _go.indicator.gauge.Bar | IndicatorGaugeBarDict | None
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    shape: Literal["angular", "bullet"] | None
    stepdefaults: _go.indicator.gauge.Step | IndicatorGaugeStepDict | None
    steps: Sequence[_go.indicator.gauge.Step | IndicatorGaugeStepDict] | None
    threshold: _go.indicator.gauge.Threshold | IndicatorGaugeThresholdDict | None


class IndicatorGaugeStepDict(TypedDict, total=False):
    color: Color | None
    line: _go.indicator.gauge.step.Line | IndicatorGaugeStepLineDict | None
    name: str | float | None
    range: ArrayLike[SupportsFloat] | None
    templateitemname: str | float | None
    thickness: SupportsFloat | None


IndicatorGaugeStepLineDict: TypeAlias = BoxLineDict


class IndicatorGaugeThresholdDict(TypedDict, total=False):
    line: _go.indicator.gauge.threshold.Line | IndicatorGaugeThresholdLineDict | None
    thickness: SupportsFloat | None
    value: SupportsFloat | None


IndicatorGaugeThresholdLineDict: TypeAlias = BoxLineDict


class IndicatorLegendgrouptitleDict(TypedDict, total=False):
    font: _go.indicator.legendgrouptitle.Font | IndicatorLegendgrouptitleFontDict | None
    text: str | float | None


IndicatorLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class IndicatorNumberDict(TypedDict, total=False):
    font: _go.indicator.number.Font | IndicatorNumberFontDict | None
    prefix: str | float | None
    suffix: str | float | None
    valueformat: str | float | None


IndicatorNumberFontDict: TypeAlias = BarLegendgrouptitleFontDict


class IndicatorTitleDict(TypedDict, total=False):
    align: Literal["left", "center", "right"] | None
    font: _go.indicator.title.Font | IndicatorTitleFontDict | None
    text: str | float | None


IndicatorTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class IsosurfaceCapsDict(TypedDict, total=False):
    x: _go.isosurface.caps.X | IsosurfaceCapsXDict | None
    y: _go.isosurface.caps.Y | IsosurfaceCapsYDict | None
    z: _go.isosurface.caps.Z | IsosurfaceCapsZDict | None


class IsosurfaceCapsXDict(TypedDict, total=False):
    fill: SupportsFloat | None
    show: bool | None


IsosurfaceCapsYDict: TypeAlias = IsosurfaceCapsXDict


IsosurfaceCapsZDict: TypeAlias = IsosurfaceCapsXDict


class IsosurfaceColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.isosurface.colorbar.Tickfont | IsosurfaceColorBarTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.isosurface.colorbar.Tickformatstop
        | IsosurfaceColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.isosurface.colorbar.Tickformatstop
            | IsosurfaceColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.isosurface.colorbar.Title | IsosurfaceColorBarTitleDict | str | float | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


IsosurfaceColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


IsosurfaceColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class IsosurfaceColorBarTitleDict(TypedDict, total=False):
    font: _go.isosurface.colorbar.title.Font | IsosurfaceColorBarTitleFontDict | None
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


IsosurfaceColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class IsosurfaceContourDict(TypedDict, total=False):
    color: Color | None
    show: bool | None
    width: SupportsFloat | None


class IsosurfaceDict(TypedDict, total=False):
    type: Literal["isosurface"]
    autocolorscale: bool | None
    caps: _go.isosurface.Caps | IsosurfaceCapsDict | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    coloraxis: str | None
    colorbar: _go.isosurface.ColorBar | IsosurfaceColorBarDict | None
    colorscale: Colorscale | None
    contour: _go.isosurface.Contour | IsosurfaceContourDict | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    flatshading: bool | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.isosurface.Hoverlabel | IsosurfaceHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    isomax: SupportsFloat | None
    isomin: SupportsFloat | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.isosurface.Legendgrouptitle | IsosurfaceLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    lighting: _go.isosurface.Lighting | IsosurfaceLightingDict | None
    lightposition: _go.isosurface.Lightposition | IsosurfaceLightpositionDict | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    reversescale: bool | None
    scene: str | None
    showlegend: bool | None
    showscale: bool | None
    slices: _go.isosurface.Slices | IsosurfaceSlicesDict | None
    spaceframe: _go.isosurface.Spaceframe | IsosurfaceSpaceframeDict | None
    surface: _go.isosurface.Surface | IsosurfaceSurfaceDict | None
    text: str | float | ArrayLike[(str | float)] | None
    uid: str | float | None
    uirevision: Any
    value: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    valuehoverformat: str | float | None
    visible: Literal[True, False, "legendonly"] | None
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xhoverformat: str | float | None
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yhoverformat: str | float | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zhoverformat: str | float | None


class IsosurfaceHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.isosurface.hoverlabel.Font | IsosurfaceHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


IsosurfaceHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class IsosurfaceLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.isosurface.legendgrouptitle.Font | IsosurfaceLegendgrouptitleFontDict | None
    )
    text: str | float | None


IsosurfaceLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


IsosurfaceLightingDict: TypeAlias = ConeLightingDict


IsosurfaceLightpositionDict: TypeAlias = ConeLightpositionDict


class IsosurfaceSlicesDict(TypedDict, total=False):
    x: _go.isosurface.slices.X | IsosurfaceSlicesXDict | None
    y: _go.isosurface.slices.Y | IsosurfaceSlicesYDict | None
    z: _go.isosurface.slices.Z | IsosurfaceSlicesZDict | None


class IsosurfaceSlicesXDict(TypedDict, total=False):
    fill: SupportsFloat | None
    locations: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    show: bool | None


IsosurfaceSlicesYDict: TypeAlias = IsosurfaceSlicesXDict


IsosurfaceSlicesZDict: TypeAlias = IsosurfaceSlicesXDict


IsosurfaceSpaceframeDict: TypeAlias = IsosurfaceCapsXDict


class IsosurfaceSurfaceDict(TypedDict, total=False):
    count: int | None
    fill: SupportsFloat | None
    pattern: Literal["A", "B", "C", "D", "E", "all", "odd", "even"] | str | None
    show: bool | None


class LayoutActiveselectionDict(TypedDict, total=False):
    fillcolor: Color | None
    opacity: SupportsFloat | None


LayoutActiveshapeDict: TypeAlias = LayoutActiveselectionDict


class LayoutAnnotationDict(TypedDict, total=False):
    align: Literal["left", "center", "right"] | None
    arrowcolor: Color | None
    arrowhead: int | None
    arrowside: Literal["end", "start", "none"] | str | None
    arrowsize: SupportsFloat | None
    arrowwidth: SupportsFloat | None
    ax: Any
    axref: Literal["pixel"] | str | None
    ay: Any
    ayref: Literal["pixel"] | str | None
    bgcolor: Color | None
    bordercolor: Color | None
    borderpad: SupportsFloat | None
    borderwidth: SupportsFloat | None
    captureevents: bool | None
    clicktoshow: Literal[False, "onoff", "onout"] | None
    font: _go.layout.annotation.Font | LayoutAnnotationFontDict | None
    height: SupportsFloat | None
    hoverlabel: _go.layout.annotation.Hoverlabel | LayoutAnnotationHoverlabelDict | None
    hovertext: str | float | None
    name: str | float | None
    opacity: SupportsFloat | None
    showarrow: bool | None
    standoff: SupportsFloat | None
    startarrowhead: int | None
    startarrowsize: SupportsFloat | None
    startstandoff: SupportsFloat | None
    templateitemname: str | float | None
    text: str | float | None
    textangle: SupportsFloat | None
    valign: Literal["top", "middle", "bottom"] | None
    visible: bool | None
    width: SupportsFloat | None
    x: Any
    xanchor: Literal["auto", "left", "center", "right"] | None
    xclick: Any
    xref: Literal["paper"] | str | None
    xshift: SupportsFloat | None
    y: Any
    yanchor: Literal["auto", "top", "middle", "bottom"] | None
    yclick: Any
    yref: Literal["paper"] | str | None
    yshift: SupportsFloat | None


LayoutAnnotationFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutAnnotationHoverlabelDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    font: (
        _go.layout.annotation.hoverlabel.Font
        | LayoutAnnotationHoverlabelFontDict
        | None
    )


LayoutAnnotationHoverlabelFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutColoraxisColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.layout.coloraxis.colorbar.Tickfont
        | LayoutColoraxisColorBarTickfontDict
        | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.layout.coloraxis.colorbar.Tickformatstop
        | LayoutColoraxisColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.layout.coloraxis.colorbar.Tickformatstop
            | LayoutColoraxisColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.layout.coloraxis.colorbar.Title
        | LayoutColoraxisColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


LayoutColoraxisColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutColoraxisColorBarTickformatstopDict: TypeAlias = (
    BarMarkerColorBarTickformatstopDict
)


class LayoutColoraxisColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.layout.coloraxis.colorbar.title.Font
        | LayoutColoraxisColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


LayoutColoraxisColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutColoraxisDict(TypedDict, total=False):
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    colorbar: _go.layout.coloraxis.ColorBar | LayoutColoraxisColorBarDict | None
    colorscale: Colorscale | None
    reversescale: bool | None
    showscale: bool | None


class LayoutColorscaleDict(TypedDict, total=False):
    diverging: Colorscale | None
    sequential: Colorscale | None
    sequentialminus: Colorscale | None


class LayoutDict(
    TypedDict,
    total=False,
    extra_items="_go.layout.Coloraxis | LayoutColoraxisDict | None | _go.layout.Geo | LayoutGeoDict | _go.layout.Legend | LayoutLegendDict | _go.layout.Map | LayoutMapDict | _go.layout.Polar | LayoutPolarDict | _go.layout.Scene | LayoutSceneDict | _go.layout.Smith | LayoutSmithDict | _go.layout.Ternary | LayoutTernaryDict | _go.layout.XAxis | LayoutXAxisDict | _go.layout.YAxis | LayoutYAxisDict",
):
    activeselection: _go.layout.Activeselection | LayoutActiveselectionDict | None
    activeshape: _go.layout.Activeshape | LayoutActiveshapeDict | None
    annotationdefaults: _go.layout.Annotation | LayoutAnnotationDict | None
    annotations: Sequence[_go.layout.Annotation | LayoutAnnotationDict] | None
    autosize: bool | None
    autotypenumbers: Literal["convert types", "strict"] | None
    barcornerradius: Any
    bargap: SupportsFloat | None
    bargroupgap: SupportsFloat | None
    barmode: Literal["stack", "group", "overlay", "relative"] | None
    barnorm: Literal["", "fraction", "percent"] | None
    boxgap: SupportsFloat | None
    boxgroupgap: SupportsFloat | None
    boxmode: Literal["group", "overlay"] | None
    calendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    clickanywhere: bool | None
    clickmode: Literal["event", "select", "none"] | str | None
    coloraxis2: _go.layout.Coloraxis | LayoutColoraxisDict | None
    coloraxis3: _go.layout.Coloraxis | LayoutColoraxisDict | None
    coloraxis4: _go.layout.Coloraxis | LayoutColoraxisDict | None
    coloraxis5: _go.layout.Coloraxis | LayoutColoraxisDict | None
    coloraxis: _go.layout.Coloraxis | LayoutColoraxisDict | None
    colorscale: _go.layout.Colorscale | LayoutColorscaleDict | None
    colorway: ArrayLike[Color] | None
    computed: Any
    datarevision: Any
    dragmode: (
        Literal[
            "zoom",
            "pan",
            "select",
            "lasso",
            "drawclosedpath",
            "drawopenpath",
            "drawline",
            "drawrect",
            "drawcircle",
            "orbit",
            "turntable",
            False,
        ]
        | None
    )
    editrevision: Any
    extendfunnelareacolors: bool | None
    extendiciclecolors: bool | None
    extendpiecolors: bool | None
    extendsunburstcolors: bool | None
    extendtreemapcolors: bool | None
    font: _go.layout.Font | LayoutFontDict | None
    funnelareacolorway: ArrayLike[Color] | None
    funnelgap: SupportsFloat | None
    funnelgroupgap: SupportsFloat | None
    funnelmode: Literal["stack", "group", "overlay"] | None
    geo2: _go.layout.Geo | LayoutGeoDict | None
    geo3: _go.layout.Geo | LayoutGeoDict | None
    geo4: _go.layout.Geo | LayoutGeoDict | None
    geo5: _go.layout.Geo | LayoutGeoDict | None
    geo: _go.layout.Geo | LayoutGeoDict | None
    grid: _go.layout.Grid | LayoutGridDict | None
    height: SupportsFloat | None
    hiddenlabels: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    hoveranywhere: bool | None
    hoverdistance: int | None
    hoverlabel: _go.layout.Hoverlabel | LayoutHoverlabelDict | None
    hovermode: Literal["x", "y", "closest", False, "x unified", "y unified"] | None
    hoversort: Literal["trace", "value descending", "value ascending"] | None
    hoversubplots: Literal["single", "overlaying", "axis"] | None
    iciclecolorway: ArrayLike[Color] | None
    imagedefaults: _go.layout.Image | LayoutImageDict | None
    images: Sequence[_go.layout.Image | LayoutImageDict] | None
    legend2: _go.layout.Legend | LayoutLegendDict | None
    legend3: _go.layout.Legend | LayoutLegendDict | None
    legend4: _go.layout.Legend | LayoutLegendDict | None
    legend5: _go.layout.Legend | LayoutLegendDict | None
    legend: _go.layout.Legend | LayoutLegendDict | None
    map2: _go.layout.Map | LayoutMapDict | None
    map3: _go.layout.Map | LayoutMapDict | None
    map4: _go.layout.Map | LayoutMapDict | None
    map5: _go.layout.Map | LayoutMapDict | None
    map: _go.layout.Map | LayoutMapDict | None
    margin: _go.layout.Margin | LayoutMarginDict | None
    meta: Any
    minreducedheight: SupportsFloat | None
    minreducedwidth: SupportsFloat | None
    modebar: _go.layout.Modebar | LayoutModebarDict | None
    newselection: _go.layout.Newselection | LayoutNewselectionDict | None
    newshape: _go.layout.Newshape | LayoutNewshapeDict | None
    paper_bgcolor: Color | None
    piecolorway: ArrayLike[Color] | None
    plot_bgcolor: Color | None
    polar2: _go.layout.Polar | LayoutPolarDict | None
    polar3: _go.layout.Polar | LayoutPolarDict | None
    polar4: _go.layout.Polar | LayoutPolarDict | None
    polar5: _go.layout.Polar | LayoutPolarDict | None
    polar: _go.layout.Polar | LayoutPolarDict | None
    scattergap: SupportsFloat | None
    scattermode: Literal["group", "overlay"] | None
    scene2: _go.layout.Scene | LayoutSceneDict | None
    scene3: _go.layout.Scene | LayoutSceneDict | None
    scene4: _go.layout.Scene | LayoutSceneDict | None
    scene5: _go.layout.Scene | LayoutSceneDict | None
    scene: _go.layout.Scene | LayoutSceneDict | None
    selectdirection: Literal["h", "v", "d", "any"] | None
    selectiondefaults: _go.layout.Selection | LayoutSelectionDict | None
    selectionrevision: Any
    selections: Sequence[_go.layout.Selection | LayoutSelectionDict] | None
    separators: str | float | None
    shapedefaults: _go.layout.Shape | LayoutShapeDict | None
    shapes: Sequence[_go.layout.Shape | LayoutShapeDict] | None
    showlegend: bool | None
    sliderdefaults: _go.layout.Slider | LayoutSliderDict | None
    sliders: Sequence[_go.layout.Slider | LayoutSliderDict] | None
    smith2: _go.layout.Smith | LayoutSmithDict | None
    smith3: _go.layout.Smith | LayoutSmithDict | None
    smith4: _go.layout.Smith | LayoutSmithDict | None
    smith5: _go.layout.Smith | LayoutSmithDict | None
    smith: _go.layout.Smith | LayoutSmithDict | None
    spikedistance: int | None
    sunburstcolorway: ArrayLike[Color] | None
    template: _go.layout.Template | LayoutTemplateDict | str | None
    ternary2: _go.layout.Ternary | LayoutTernaryDict | None
    ternary3: _go.layout.Ternary | LayoutTernaryDict | None
    ternary4: _go.layout.Ternary | LayoutTernaryDict | None
    ternary5: _go.layout.Ternary | LayoutTernaryDict | None
    ternary: _go.layout.Ternary | LayoutTernaryDict | None
    title: _go.layout.Title | LayoutTitleDict | str | float | None
    transition: _go.layout.Transition | LayoutTransitionDict | None
    treemapcolorway: ArrayLike[Color] | None
    uirevision: Any
    uniformtext: _go.layout.Uniformtext | LayoutUniformtextDict | None
    updatemenudefaults: _go.layout.Updatemenu | LayoutUpdatemenuDict | None
    updatemenus: Sequence[_go.layout.Updatemenu | LayoutUpdatemenuDict] | None
    violingap: SupportsFloat | None
    violingroupgap: SupportsFloat | None
    violinmode: Literal["group", "overlay"] | None
    waterfallgap: SupportsFloat | None
    waterfallgroupgap: SupportsFloat | None
    waterfallmode: Literal["group", "overlay"] | None
    width: SupportsFloat | None
    xaxis2: _go.layout.XAxis | LayoutXAxisDict | None
    xaxis3: _go.layout.XAxis | LayoutXAxisDict | None
    xaxis4: _go.layout.XAxis | LayoutXAxisDict | None
    xaxis5: _go.layout.XAxis | LayoutXAxisDict | None
    xaxis: _go.layout.XAxis | LayoutXAxisDict | None
    yaxis2: _go.layout.YAxis | LayoutYAxisDict | None
    yaxis3: _go.layout.YAxis | LayoutYAxisDict | None
    yaxis4: _go.layout.YAxis | LayoutYAxisDict | None
    yaxis5: _go.layout.YAxis | LayoutYAxisDict | None
    yaxis: _go.layout.YAxis | LayoutYAxisDict | None


LayoutFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutGeoCenterDict(TypedDict, total=False):
    lat: SupportsFloat | None
    lon: SupportsFloat | None


class LayoutGeoDict(TypedDict, total=False):
    bgcolor: Color | None
    center: _go.layout.geo.Center | LayoutGeoCenterDict | None
    coastlinecolor: Color | None
    coastlinewidth: SupportsFloat | None
    countrycolor: Color | None
    countrywidth: SupportsFloat | None
    domain: _go.layout.geo.Domain | LayoutGeoDomainDict | None
    fitbounds: Literal[False, "locations", "geojson"] | None
    framecolor: Color | None
    framewidth: SupportsFloat | None
    lakecolor: Color | None
    landcolor: Color | None
    lataxis: _go.layout.geo.Lataxis | LayoutGeoLataxisDict | None
    lonaxis: _go.layout.geo.Lonaxis | LayoutGeoLonaxisDict | None
    oceancolor: Color | None
    projection: _go.layout.geo.Projection | LayoutGeoProjectionDict | None
    resolution: Literal[110, 50] | None
    rivercolor: Color | None
    riverwidth: SupportsFloat | None
    scope: (
        Literal[
            "africa",
            "antarctica",
            "asia",
            "europe",
            "north america",
            "oceania",
            "south america",
            "usa",
            "world",
        ]
        | None
    )
    showcoastlines: bool | None
    showcountries: bool | None
    showframe: bool | None
    showlakes: bool | None
    showland: bool | None
    showocean: bool | None
    showrivers: bool | None
    showsubunits: bool | None
    subunitcolor: Color | None
    subunitwidth: SupportsFloat | None
    uirevision: Any
    visible: bool | None


LayoutGeoDomainDict: TypeAlias = FunnelareaDomainDict


class LayoutGeoLataxisDict(TypedDict, total=False):
    dtick: SupportsFloat | None
    gridcolor: Color | None
    griddash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    gridwidth: SupportsFloat | None
    range: ArrayLike[SupportsFloat] | None
    showgrid: bool | None
    tick0: SupportsFloat | None


LayoutGeoLonaxisDict: TypeAlias = LayoutGeoLataxisDict


class LayoutGeoProjectionDict(TypedDict, total=False):
    distance: SupportsFloat | None
    maxscale: SupportsFloat | None
    minscale: SupportsFloat | None
    parallels: ArrayLike[SupportsFloat] | None
    rotation: (
        _go.layout.geo.projection.Rotation | LayoutGeoProjectionRotationDict | None
    )
    scale: SupportsFloat | None
    tilt: SupportsFloat | None
    type: (
        Literal[
            "airy",
            "aitoff",
            "albers",
            "albers usa",
            "august",
            "azimuthal equal area",
            "azimuthal equidistant",
            "baker",
            "bertin1953",
            "boggs",
            "bonne",
            "bottomley",
            "bromley",
            "collignon",
            "conic conformal",
            "conic equal area",
            "conic equidistant",
            "craig",
            "craster",
            "cylindrical equal area",
            "cylindrical stereographic",
            "eckert1",
            "eckert2",
            "eckert3",
            "eckert4",
            "eckert5",
            "eckert6",
            "eisenlohr",
            "equal earth",
            "equirectangular",
            "fahey",
            "foucaut",
            "foucaut sinusoidal",
            "ginzburg4",
            "ginzburg5",
            "ginzburg6",
            "ginzburg8",
            "ginzburg9",
            "gnomonic",
            "gringorten",
            "gringorten quincuncial",
            "guyou",
            "hammer",
            "hill",
            "homolosine",
            "hufnagel",
            "hyperelliptical",
            "kavrayskiy7",
            "lagrange",
            "larrivee",
            "laskowski",
            "loximuthal",
            "mercator",
            "miller",
            "mollweide",
            "mt flat polar parabolic",
            "mt flat polar quartic",
            "mt flat polar sinusoidal",
            "natural earth",
            "natural earth1",
            "natural earth2",
            "nell hammer",
            "nicolosi",
            "orthographic",
            "patterson",
            "peirce quincuncial",
            "polyconic",
            "rectangular polyconic",
            "robinson",
            "satellite",
            "sinu mollweide",
            "sinusoidal",
            "stereographic",
            "times",
            "transverse mercator",
            "van der grinten",
            "van der grinten2",
            "van der grinten3",
            "van der grinten4",
            "wagner4",
            "wagner6",
            "wiechel",
            "winkel tripel",
            "winkel3",
        ]
        | None
    )


class LayoutGeoProjectionRotationDict(TypedDict, total=False):
    lat: SupportsFloat | None
    lon: SupportsFloat | None
    roll: SupportsFloat | None


class LayoutGridDict(TypedDict, total=False):
    columns: int | None
    domain: _go.layout.grid.Domain | LayoutGridDomainDict | None
    pattern: Literal["independent", "coupled"] | None
    roworder: Literal["top to bottom", "bottom to top"] | None
    rows: int | None
    subplots: ArrayLike[ArrayLike[(Literal[""] | str)]] | None
    xaxes: ArrayLike[(Literal[""] | str)] | None
    xgap: SupportsFloat | None
    xside: Literal["bottom", "bottom plot", "top plot", "top"] | None
    yaxes: ArrayLike[(Literal[""] | str)] | None
    ygap: SupportsFloat | None
    yside: Literal["left", "left plot", "right plot", "right"] | None


class LayoutGridDomainDict(TypedDict, total=False):
    x: ArrayLike[SupportsFloat] | None
    y: ArrayLike[SupportsFloat] | None


class LayoutHoverlabelDict(TypedDict, total=False):
    align: Literal["left", "right", "auto"] | None
    bgcolor: Color | None
    bordercolor: Color | None
    font: _go.layout.hoverlabel.Font | LayoutHoverlabelFontDict | None
    grouptitlefont: (
        _go.layout.hoverlabel.Grouptitlefont | LayoutHoverlabelGrouptitlefontDict | None
    )
    namelength: int | None
    showarrow: bool | None


LayoutHoverlabelFontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutHoverlabelGrouptitlefontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutImageDict(TypedDict, total=False):
    layer: Literal["below", "above"] | None
    name: str | float | None
    opacity: SupportsFloat | None
    sizex: SupportsFloat | None
    sizey: SupportsFloat | None
    sizing: Literal["fill", "contain", "stretch"] | None
    source: str | ImageLike | None
    templateitemname: str | float | None
    visible: bool | None
    x: Any
    xanchor: Literal["left", "center", "right"] | None
    xref: Literal["paper"] | str | None
    y: Any
    yanchor: Literal["top", "middle", "bottom"] | None
    yref: Literal["paper"] | str | None


class LayoutLegendDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    entrywidth: SupportsFloat | None
    entrywidthmode: Literal["fraction", "pixels"] | None
    font: _go.layout.legend.Font | LayoutLegendFontDict | None
    groupclick: Literal["toggleitem", "togglegroup"] | None
    groupdoubleclick: Literal["toggleitem", "togglegroup"] | None
    grouptitlefont: (
        _go.layout.legend.Grouptitlefont | LayoutLegendGrouptitlefontDict | None
    )
    indentation: SupportsFloat | None
    itemclick: Literal["toggle", "toggleothers", False] | None
    itemdoubleclick: Literal["toggle", "toggleothers", False] | None
    itemsizing: Literal["trace", "constant"] | None
    itemwidth: SupportsFloat | None
    maxheight: SupportsFloat | None
    orientation: Literal["v", "h"] | None
    title: _go.layout.legend.Title | LayoutLegendTitleDict | str | float | None
    titleclick: Literal["toggle", "toggleothers", False] | None
    titledoubleclick: Literal["toggle", "toggleothers", False] | None
    tracegroupgap: SupportsFloat | None
    traceorder: Literal["reversed", "grouped", "normal"] | str | None
    uirevision: Any
    valign: Literal["top", "middle", "bottom"] | None
    visible: bool | None
    x: SupportsFloat | None
    xanchor: Literal["auto", "left", "center", "right"] | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["auto", "top", "middle", "bottom"] | None
    yref: Literal["container", "paper"] | None


LayoutLegendFontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutLegendGrouptitlefontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutLegendTitleDict(TypedDict, total=False):
    font: _go.layout.legend.title.Font | LayoutLegendTitleFontDict | None
    side: Literal["top", "left", "top left", "top center", "top right"] | None
    text: str | float | None


LayoutLegendTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutMapBoundsDict(TypedDict, total=False):
    east: SupportsFloat | None
    north: SupportsFloat | None
    south: SupportsFloat | None
    west: SupportsFloat | None


LayoutMapCenterDict: TypeAlias = LayoutGeoCenterDict


class LayoutMapDict(TypedDict, total=False):
    bearing: SupportsFloat | None
    bounds: _go.layout.map.Bounds | LayoutMapBoundsDict | None
    center: _go.layout.map.Center | LayoutMapCenterDict | None
    domain: _go.layout.map.Domain | LayoutMapDomainDict | None
    fitbounds: Literal[False, "locations"] | None
    layerdefaults: _go.layout.map.Layer | LayoutMapLayerDict | None
    layers: Sequence[_go.layout.map.Layer | LayoutMapLayerDict] | None
    pitch: SupportsFloat | None
    style: Any
    uirevision: Any
    zoom: SupportsFloat | None


LayoutMapDomainDict: TypeAlias = FunnelareaDomainDict


class LayoutMapLayerCircleDict(TypedDict, total=False):
    radius: SupportsFloat | None


class LayoutMapLayerDict(TypedDict, total=False):
    below: str | float | None
    circle: _go.layout.map.layer.Circle | LayoutMapLayerCircleDict | None
    color: Color | None
    coordinates: Any
    fill: _go.layout.map.layer.Fill | LayoutMapLayerFillDict | None
    line: _go.layout.map.layer.Line | LayoutMapLayerLineDict | None
    maxzoom: SupportsFloat | None
    minzoom: SupportsFloat | None
    name: str | float | None
    opacity: SupportsFloat | None
    source: Any
    sourceattribution: str | float | None
    sourcelayer: str | float | None
    sourcetype: Literal["geojson", "vector", "raster", "image"] | None
    symbol: _go.layout.map.layer.Symbol | LayoutMapLayerSymbolDict | None
    templateitemname: str | float | None
    type: Literal["circle", "line", "fill", "symbol", "raster"] | None
    visible: bool | None


class LayoutMapLayerFillDict(TypedDict, total=False):
    outlinecolor: Color | None


class LayoutMapLayerLineDict(TypedDict, total=False):
    dash: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    width: SupportsFloat | None


class LayoutMapLayerSymbolDict(TypedDict, total=False):
    icon: str | float | None
    iconsize: SupportsFloat | None
    placement: Literal["point", "line", "line-center"] | None
    text: str | float | None
    textfont: (
        _go.layout.map.layer.symbol.Textfont | LayoutMapLayerSymbolTextfontDict | None
    )
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
        ]
        | None
    )


class LayoutMapLayerSymbolTextfontDict(TypedDict, total=False):
    color: Color | None
    family: str | None
    size: SupportsFloat | None
    style: Literal["normal", "italic"] | None
    weight: int | Literal["normal", "bold"] | None


class LayoutMarginDict(TypedDict, total=False):
    autoexpand: bool | None
    b: SupportsFloat | None
    l: SupportsFloat | None
    pad: SupportsFloat | None
    r: SupportsFloat | None
    t: SupportsFloat | None


class LayoutModebarDict(TypedDict, total=False):
    activecolor: Color | None
    add: str | float | ArrayLike[(str | float)] | None
    bgcolor: Color | None
    color: Color | None
    orientation: Literal["v", "h"] | None
    remove: str | float | ArrayLike[(str | float)] | None
    uirevision: Any


class LayoutNewselectionDict(TypedDict, total=False):
    line: _go.layout.newselection.Line | LayoutNewselectionLineDict | None
    mode: Literal["immediate", "gradual"] | None


LayoutNewselectionLineDict: TypeAlias = FunnelConnectorLineDict


class LayoutNewshapeDict(TypedDict, total=False):
    drawdirection: Literal["ortho", "horizontal", "vertical", "diagonal"] | None
    fillcolor: Color | None
    fillrule: Literal["evenodd", "nonzero"] | None
    label: _go.layout.newshape.Label | LayoutNewshapeLabelDict | None
    layer: Literal["below", "above", "between"] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.layout.newshape.Legendgrouptitle | LayoutNewshapeLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.layout.newshape.Line | LayoutNewshapeLineDict | None
    name: str | float | None
    opacity: SupportsFloat | None
    showlegend: bool | None
    visible: Literal[True, False, "legendonly"] | None


class LayoutNewshapeLabelDict(TypedDict, total=False):
    font: _go.layout.newshape.label.Font | LayoutNewshapeLabelFontDict | None
    padding: SupportsFloat | None
    text: str | float | None
    textangle: SupportsFloat | None
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
            "start",
            "middle",
            "end",
        ]
        | None
    )
    texttemplate: str | float | None
    texttemplatefallback: Any
    xanchor: Literal["auto", "left", "center", "right"] | None
    yanchor: Literal["top", "middle", "bottom"] | None


LayoutNewshapeLabelFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutNewshapeLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.layout.newshape.legendgrouptitle.Font
        | LayoutNewshapeLegendgrouptitleFontDict
        | None
    )
    text: str | float | None


LayoutNewshapeLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutNewshapeLineDict: TypeAlias = FunnelConnectorLineDict


class LayoutPolarAngularAxisDict(TypedDict, total=False):
    autotypenumbers: Literal["convert types", "strict"] | None
    categoryarray: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    categoryorder: (
        Literal[
            "trace",
            "category ascending",
            "category descending",
            "array",
            "total ascending",
            "total descending",
            "min ascending",
            "min descending",
            "max ascending",
            "max descending",
            "sum ascending",
            "sum descending",
            "mean ascending",
            "mean descending",
            "geometric mean ascending",
            "geometric mean descending",
            "median ascending",
            "median descending",
        ]
        | None
    )
    color: Color | None
    direction: Literal["counterclockwise", "clockwise"] | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    gridcolor: Color | None
    griddash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    gridwidth: SupportsFloat | None
    hoverformat: str | float | None
    labelalias: Any
    layer: Literal["above traces", "below traces"] | None
    linecolor: Color | None
    linewidth: SupportsFloat | None
    minexponent: SupportsFloat | None
    minorloglabels: Literal["small digits", "complete", "none"] | None
    nticks: int | None
    period: SupportsFloat | None
    rotation: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showgrid: bool | None
    showline: bool | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thetaunit: Literal["radians", "degrees"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.layout.polar.angularaxis.Tickfont
        | LayoutPolarAngularAxisTickfontDict
        | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.layout.polar.angularaxis.Tickformatstop
        | LayoutPolarAngularAxisTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.layout.polar.angularaxis.Tickformatstop
            | LayoutPolarAngularAxisTickformatstopDict
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    type: Literal["-", "linear", "category"] | None
    uirevision: Any
    visible: bool | None


LayoutPolarAngularAxisTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutPolarAngularAxisTickformatstopDict: TypeAlias = (
    BarMarkerColorBarTickformatstopDict
)


class LayoutPolarDict(TypedDict, total=False):
    angularaxis: _go.layout.polar.AngularAxis | LayoutPolarAngularAxisDict | None
    bargap: SupportsFloat | None
    barmode: Literal["stack", "overlay"] | None
    bgcolor: Color | None
    domain: _go.layout.polar.Domain | LayoutPolarDomainDict | None
    gridshape: Literal["circular", "linear"] | None
    hole: SupportsFloat | None
    radialaxis: _go.layout.polar.RadialAxis | LayoutPolarRadialAxisDict | None
    sector: ArrayLike[SupportsFloat] | None
    uirevision: Any


LayoutPolarDomainDict: TypeAlias = FunnelareaDomainDict


class LayoutPolarRadialAxisAutorangeoptionsDict(TypedDict, total=False):
    clipmax: Any
    clipmin: Any
    include: Any
    maxallowed: Any
    minallowed: Any


class LayoutPolarRadialAxisDict(TypedDict, total=False):
    angle: SupportsFloat | None
    autorange: (
        Literal[True, False, "reversed", "min reversed", "max reversed", "min", "max"]
        | None
    )
    autorangeoptions: (
        _go.layout.polar.radialaxis.Autorangeoptions
        | LayoutPolarRadialAxisAutorangeoptionsDict
        | None
    )
    autotickangles: ArrayLike[SupportsFloat] | None
    autotypenumbers: Literal["convert types", "strict"] | None
    calendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    categoryarray: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    categoryorder: (
        Literal[
            "trace",
            "category ascending",
            "category descending",
            "array",
            "total ascending",
            "total descending",
            "min ascending",
            "min descending",
            "max ascending",
            "max descending",
            "sum ascending",
            "sum descending",
            "mean ascending",
            "mean descending",
            "geometric mean ascending",
            "geometric mean descending",
            "median ascending",
            "median descending",
        ]
        | None
    )
    color: Color | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    gridcolor: Color | None
    griddash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    gridwidth: SupportsFloat | None
    hoverformat: str | float | None
    labelalias: Any
    layer: Literal["above traces", "below traces"] | None
    linecolor: Color | None
    linewidth: SupportsFloat | None
    maxallowed: Any
    minallowed: Any
    minexponent: SupportsFloat | None
    minorloglabels: Literal["small digits", "complete", "none"] | None
    nticks: int | None
    range: ArrayLike[Any] | None
    rangemode: Literal["tozero", "nonnegative", "normal"] | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showgrid: bool | None
    showline: bool | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    side: Literal["clockwise", "counterclockwise"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.layout.polar.radialaxis.Tickfont | LayoutPolarRadialAxisTickfontDict | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.layout.polar.radialaxis.Tickformatstop
        | LayoutPolarRadialAxisTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.layout.polar.radialaxis.Tickformatstop
            | LayoutPolarRadialAxisTickformatstopDict
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.layout.polar.radialaxis.Title
        | LayoutPolarRadialAxisTitleDict
        | str
        | float
        | None
    )
    type: Literal["-", "linear", "log", "date", "category"] | None
    uirevision: Any
    visible: bool | None


LayoutPolarRadialAxisTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutPolarRadialAxisTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class LayoutPolarRadialAxisTitleDict(TypedDict, total=False):
    font: (
        _go.layout.polar.radialaxis.title.Font
        | LayoutPolarRadialAxisTitleFontDict
        | None
    )
    text: str | float | None


LayoutPolarRadialAxisTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutSceneAnnotationDict(TypedDict, total=False):
    align: Literal["left", "center", "right"] | None
    arrowcolor: Color | None
    arrowhead: int | None
    arrowside: Literal["end", "start", "none"] | str | None
    arrowsize: SupportsFloat | None
    arrowwidth: SupportsFloat | None
    ax: SupportsFloat | None
    ay: SupportsFloat | None
    bgcolor: Color | None
    bordercolor: Color | None
    borderpad: SupportsFloat | None
    borderwidth: SupportsFloat | None
    captureevents: bool | None
    font: _go.layout.scene.annotation.Font | LayoutSceneAnnotationFontDict | None
    height: SupportsFloat | None
    hoverlabel: (
        _go.layout.scene.annotation.Hoverlabel
        | LayoutSceneAnnotationHoverlabelDict
        | None
    )
    hovertext: str | float | None
    name: str | float | None
    opacity: SupportsFloat | None
    showarrow: bool | None
    standoff: SupportsFloat | None
    startarrowhead: int | None
    startarrowsize: SupportsFloat | None
    startstandoff: SupportsFloat | None
    templateitemname: str | float | None
    text: str | float | None
    textangle: SupportsFloat | None
    valign: Literal["top", "middle", "bottom"] | None
    visible: bool | None
    width: SupportsFloat | None
    x: Any
    xanchor: Literal["auto", "left", "center", "right"] | None
    xshift: SupportsFloat | None
    y: Any
    yanchor: Literal["auto", "top", "middle", "bottom"] | None
    yshift: SupportsFloat | None
    z: Any


LayoutSceneAnnotationFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutSceneAnnotationHoverlabelDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    font: (
        _go.layout.scene.annotation.hoverlabel.Font
        | LayoutSceneAnnotationHoverlabelFontDict
        | None
    )


LayoutSceneAnnotationHoverlabelFontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutSceneAspectratioDict: TypeAlias = ConeLightpositionDict


LayoutSceneCameraCenterDict: TypeAlias = ConeLightpositionDict


class LayoutSceneCameraDict(TypedDict, total=False):
    center: _go.layout.scene.camera.Center | LayoutSceneCameraCenterDict | None
    eye: _go.layout.scene.camera.Eye | LayoutSceneCameraEyeDict | None
    projection: (
        _go.layout.scene.camera.Projection | LayoutSceneCameraProjectionDict | None
    )
    up: _go.layout.scene.camera.Up | LayoutSceneCameraUpDict | None


LayoutSceneCameraEyeDict: TypeAlias = ConeLightpositionDict


class LayoutSceneCameraProjectionDict(TypedDict, total=False):
    type: Literal["perspective", "orthographic"] | None


LayoutSceneCameraUpDict: TypeAlias = ConeLightpositionDict


class LayoutSceneDict(TypedDict, total=False):
    annotationdefaults: _go.layout.scene.Annotation | LayoutSceneAnnotationDict | None
    annotations: (
        Sequence[_go.layout.scene.Annotation | LayoutSceneAnnotationDict] | None
    )
    aspectmode: Literal["auto", "cube", "data", "manual"] | None
    aspectratio: _go.layout.scene.Aspectratio | LayoutSceneAspectratioDict | None
    bgcolor: Color | None
    camera: _go.layout.scene.Camera | LayoutSceneCameraDict | None
    domain: _go.layout.scene.Domain | LayoutSceneDomainDict | None
    dragmode: Literal["orbit", "turntable", "zoom", "pan", False] | None
    hovermode: Literal["closest", False] | None
    uirevision: Any
    xaxis: _go.layout.scene.XAxis | LayoutSceneXAxisDict | None
    yaxis: _go.layout.scene.YAxis | LayoutSceneYAxisDict | None
    zaxis: _go.layout.scene.ZAxis | LayoutSceneZAxisDict | None


LayoutSceneDomainDict: TypeAlias = FunnelareaDomainDict


LayoutSceneXAxisAutorangeoptionsDict: TypeAlias = (
    LayoutPolarRadialAxisAutorangeoptionsDict
)


class LayoutSceneXAxisDict(TypedDict, total=False):
    autorange: (
        Literal[True, False, "reversed", "min reversed", "max reversed", "min", "max"]
        | None
    )
    autorangeoptions: (
        _go.layout.scene.xaxis.Autorangeoptions
        | LayoutSceneXAxisAutorangeoptionsDict
        | None
    )
    autotypenumbers: Literal["convert types", "strict"] | None
    backgroundcolor: Color | None
    calendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    categoryarray: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    categoryorder: (
        Literal[
            "trace",
            "category ascending",
            "category descending",
            "array",
            "total ascending",
            "total descending",
            "min ascending",
            "min descending",
            "max ascending",
            "max descending",
            "sum ascending",
            "sum descending",
            "mean ascending",
            "mean descending",
            "geometric mean ascending",
            "geometric mean descending",
            "median ascending",
            "median descending",
        ]
        | None
    )
    color: Color | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    gridcolor: Color | None
    gridwidth: SupportsFloat | None
    hoverformat: str | float | None
    labelalias: Any
    linecolor: Color | None
    linewidth: SupportsFloat | None
    maxallowed: Any
    minallowed: Any
    minexponent: SupportsFloat | None
    mirror: Literal[True, "ticks", False, "all", "allticks"] | None
    nticks: int | None
    range: ArrayLike[Any] | None
    rangemode: Literal["normal", "tozero", "nonnegative"] | None
    separatethousands: bool | None
    showaxeslabels: bool | None
    showbackground: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showgrid: bool | None
    showline: bool | None
    showspikes: bool | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    spikecolor: Color | None
    spikesides: bool | None
    spikethickness: SupportsFloat | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.layout.scene.xaxis.Tickfont | LayoutSceneXAxisTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.layout.scene.xaxis.Tickformatstop
        | LayoutSceneXAxisTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.layout.scene.xaxis.Tickformatstop | LayoutSceneXAxisTickformatstopDict
        ]
        | None
    )
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: _go.layout.scene.xaxis.Title | LayoutSceneXAxisTitleDict | str | float | None
    type: Literal["-", "linear", "log", "date", "category"] | None
    visible: bool | None
    zeroline: bool | None
    zerolinecolor: Color | None
    zerolinewidth: SupportsFloat | None


LayoutSceneXAxisTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutSceneXAxisTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class LayoutSceneXAxisTitleDict(TypedDict, total=False):
    font: _go.layout.scene.xaxis.title.Font | LayoutSceneXAxisTitleFontDict | None
    text: str | float | None


LayoutSceneXAxisTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutSceneYAxisAutorangeoptionsDict: TypeAlias = (
    LayoutPolarRadialAxisAutorangeoptionsDict
)


class LayoutSceneYAxisDict(TypedDict, total=False):
    autorange: (
        Literal[True, False, "reversed", "min reversed", "max reversed", "min", "max"]
        | None
    )
    autorangeoptions: (
        _go.layout.scene.yaxis.Autorangeoptions
        | LayoutSceneYAxisAutorangeoptionsDict
        | None
    )
    autotypenumbers: Literal["convert types", "strict"] | None
    backgroundcolor: Color | None
    calendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    categoryarray: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    categoryorder: (
        Literal[
            "trace",
            "category ascending",
            "category descending",
            "array",
            "total ascending",
            "total descending",
            "min ascending",
            "min descending",
            "max ascending",
            "max descending",
            "sum ascending",
            "sum descending",
            "mean ascending",
            "mean descending",
            "geometric mean ascending",
            "geometric mean descending",
            "median ascending",
            "median descending",
        ]
        | None
    )
    color: Color | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    gridcolor: Color | None
    gridwidth: SupportsFloat | None
    hoverformat: str | float | None
    labelalias: Any
    linecolor: Color | None
    linewidth: SupportsFloat | None
    maxallowed: Any
    minallowed: Any
    minexponent: SupportsFloat | None
    mirror: Literal[True, "ticks", False, "all", "allticks"] | None
    nticks: int | None
    range: ArrayLike[Any] | None
    rangemode: Literal["normal", "tozero", "nonnegative"] | None
    separatethousands: bool | None
    showaxeslabels: bool | None
    showbackground: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showgrid: bool | None
    showline: bool | None
    showspikes: bool | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    spikecolor: Color | None
    spikesides: bool | None
    spikethickness: SupportsFloat | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.layout.scene.yaxis.Tickfont | LayoutSceneYAxisTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.layout.scene.yaxis.Tickformatstop
        | LayoutSceneYAxisTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.layout.scene.yaxis.Tickformatstop | LayoutSceneYAxisTickformatstopDict
        ]
        | None
    )
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: _go.layout.scene.yaxis.Title | LayoutSceneYAxisTitleDict | str | float | None
    type: Literal["-", "linear", "log", "date", "category"] | None
    visible: bool | None
    zeroline: bool | None
    zerolinecolor: Color | None
    zerolinewidth: SupportsFloat | None


LayoutSceneYAxisTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutSceneYAxisTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class LayoutSceneYAxisTitleDict(TypedDict, total=False):
    font: _go.layout.scene.yaxis.title.Font | LayoutSceneYAxisTitleFontDict | None
    text: str | float | None


LayoutSceneYAxisTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutSceneZAxisAutorangeoptionsDict: TypeAlias = (
    LayoutPolarRadialAxisAutorangeoptionsDict
)


class LayoutSceneZAxisDict(TypedDict, total=False):
    autorange: (
        Literal[True, False, "reversed", "min reversed", "max reversed", "min", "max"]
        | None
    )
    autorangeoptions: (
        _go.layout.scene.zaxis.Autorangeoptions
        | LayoutSceneZAxisAutorangeoptionsDict
        | None
    )
    autotypenumbers: Literal["convert types", "strict"] | None
    backgroundcolor: Color | None
    calendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    categoryarray: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    categoryorder: (
        Literal[
            "trace",
            "category ascending",
            "category descending",
            "array",
            "total ascending",
            "total descending",
            "min ascending",
            "min descending",
            "max ascending",
            "max descending",
            "sum ascending",
            "sum descending",
            "mean ascending",
            "mean descending",
            "geometric mean ascending",
            "geometric mean descending",
            "median ascending",
            "median descending",
        ]
        | None
    )
    color: Color | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    gridcolor: Color | None
    gridwidth: SupportsFloat | None
    hoverformat: str | float | None
    labelalias: Any
    linecolor: Color | None
    linewidth: SupportsFloat | None
    maxallowed: Any
    minallowed: Any
    minexponent: SupportsFloat | None
    mirror: Literal[True, "ticks", False, "all", "allticks"] | None
    nticks: int | None
    range: ArrayLike[Any] | None
    rangemode: Literal["normal", "tozero", "nonnegative"] | None
    separatethousands: bool | None
    showaxeslabels: bool | None
    showbackground: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showgrid: bool | None
    showline: bool | None
    showspikes: bool | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    spikecolor: Color | None
    spikesides: bool | None
    spikethickness: SupportsFloat | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.layout.scene.zaxis.Tickfont | LayoutSceneZAxisTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.layout.scene.zaxis.Tickformatstop
        | LayoutSceneZAxisTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.layout.scene.zaxis.Tickformatstop | LayoutSceneZAxisTickformatstopDict
        ]
        | None
    )
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: _go.layout.scene.zaxis.Title | LayoutSceneZAxisTitleDict | str | float | None
    type: Literal["-", "linear", "log", "date", "category"] | None
    visible: bool | None
    zeroline: bool | None
    zerolinecolor: Color | None
    zerolinewidth: SupportsFloat | None


LayoutSceneZAxisTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutSceneZAxisTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class LayoutSceneZAxisTitleDict(TypedDict, total=False):
    font: _go.layout.scene.zaxis.title.Font | LayoutSceneZAxisTitleFontDict | None
    text: str | float | None


LayoutSceneZAxisTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutSelectionDict(TypedDict, total=False):
    line: _go.layout.selection.Line | LayoutSelectionLineDict | None
    name: str | float | None
    opacity: SupportsFloat | None
    path: str | float | None
    templateitemname: str | float | None
    type: Literal["rect", "path"] | None
    x0: Any
    x1: Any
    xref: Literal["paper"] | str | None
    y0: Any
    y1: Any
    yref: Literal["paper"] | str | None


LayoutSelectionLineDict: TypeAlias = FunnelConnectorLineDict


class LayoutShapeDict(TypedDict, total=False):
    editable: bool | None
    fillcolor: Color | None
    fillrule: Literal["evenodd", "nonzero"] | None
    label: _go.layout.shape.Label | LayoutShapeLabelDict | None
    layer: Literal["below", "above", "between"] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.layout.shape.Legendgrouptitle | LayoutShapeLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.layout.shape.Line | LayoutShapeLineDict | None
    name: str | float | None
    opacity: SupportsFloat | None
    path: str | float | None
    showlegend: bool | None
    templateitemname: str | float | None
    type: Literal["circle", "rect", "path", "line"] | None
    visible: Literal[True, False, "legendonly"] | None
    x0: Any
    x0shift: SupportsFloat | None
    x1: Any
    x1shift: SupportsFloat | None
    xanchor: Any
    xref: Literal["paper"] | str | ArrayLike[(Literal["paper"] | str)] | None
    xsizemode: Literal["scaled", "pixel"] | None
    y0: Any
    y0shift: SupportsFloat | None
    y1: Any
    y1shift: SupportsFloat | None
    yanchor: Any
    yref: Literal["paper"] | str | ArrayLike[(Literal["paper"] | str)] | None
    ysizemode: Literal["scaled", "pixel"] | None


class LayoutShapeLabelDict(TypedDict, total=False):
    font: _go.layout.shape.label.Font | LayoutShapeLabelFontDict | None
    padding: SupportsFloat | None
    text: str | float | None
    textangle: SupportsFloat | None
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
            "start",
            "middle",
            "end",
        ]
        | None
    )
    texttemplate: str | float | None
    texttemplatefallback: Any
    xanchor: Literal["auto", "left", "center", "right"] | None
    yanchor: Literal["top", "middle", "bottom"] | None


LayoutShapeLabelFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutShapeLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.layout.shape.legendgrouptitle.Font
        | LayoutShapeLegendgrouptitleFontDict
        | None
    )
    text: str | float | None


LayoutShapeLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutShapeLineDict: TypeAlias = FunnelConnectorLineDict


class LayoutSliderCurrentvalueDict(TypedDict, total=False):
    font: _go.layout.slider.currentvalue.Font | LayoutSliderCurrentvalueFontDict | None
    offset: SupportsFloat | None
    prefix: str | float | None
    suffix: str | float | None
    visible: bool | None
    xanchor: Literal["left", "center", "right"] | None


LayoutSliderCurrentvalueFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutSliderDict(TypedDict, total=False):
    active: SupportsFloat | None
    activebgcolor: Color | None
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    currentvalue: _go.layout.slider.Currentvalue | LayoutSliderCurrentvalueDict | None
    font: _go.layout.slider.Font | LayoutSliderFontDict | None
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minorticklen: SupportsFloat | None
    name: str | float | None
    pad: _go.layout.slider.Pad | LayoutSliderPadDict | None
    stepdefaults: _go.layout.slider.Step | LayoutSliderStepDict | None
    steps: Sequence[_go.layout.slider.Step | LayoutSliderStepDict] | None
    templateitemname: str | float | None
    tickcolor: Color | None
    ticklen: SupportsFloat | None
    tickwidth: SupportsFloat | None
    transition: _go.layout.slider.Transition | LayoutSliderTransitionDict | None
    visible: bool | None
    x: SupportsFloat | None
    xanchor: Literal["auto", "left", "center", "right"] | None
    y: SupportsFloat | None
    yanchor: Literal["auto", "top", "middle", "bottom"] | None


LayoutSliderFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutSliderPadDict(TypedDict, total=False):
    b: SupportsFloat | None
    l: SupportsFloat | None
    r: SupportsFloat | None
    t: SupportsFloat | None


class LayoutSliderStepDict(TypedDict, total=False):
    args: ArrayLike[Any] | None
    execute: bool | None
    label: str | float | None
    method: Literal["restyle", "relayout", "animate", "update", "skip"] | None
    name: str | float | None
    templateitemname: str | float | None
    value: str | float | None
    visible: bool | None


class LayoutSliderTransitionDict(TypedDict, total=False):
    duration: SupportsFloat | None
    easing: (
        Literal[
            "linear",
            "quad",
            "cubic",
            "sin",
            "exp",
            "circle",
            "elastic",
            "back",
            "bounce",
            "linear-in",
            "quad-in",
            "cubic-in",
            "sin-in",
            "exp-in",
            "circle-in",
            "elastic-in",
            "back-in",
            "bounce-in",
            "linear-out",
            "quad-out",
            "cubic-out",
            "sin-out",
            "exp-out",
            "circle-out",
            "elastic-out",
            "back-out",
            "bounce-out",
            "linear-in-out",
            "quad-in-out",
            "cubic-in-out",
            "sin-in-out",
            "exp-in-out",
            "circle-in-out",
            "elastic-in-out",
            "back-in-out",
            "bounce-in-out",
        ]
        | None
    )


class LayoutSmithDict(TypedDict, total=False):
    bgcolor: Color | None
    domain: _go.layout.smith.Domain | LayoutSmithDomainDict | None
    imaginaryaxis: _go.layout.smith.Imaginaryaxis | LayoutSmithImaginaryaxisDict | None
    realaxis: _go.layout.smith.Realaxis | LayoutSmithRealaxisDict | None


LayoutSmithDomainDict: TypeAlias = FunnelareaDomainDict


class LayoutSmithImaginaryaxisDict(TypedDict, total=False):
    color: Color | None
    gridcolor: Color | None
    griddash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    gridwidth: SupportsFloat | None
    hoverformat: str | float | None
    labelalias: Any
    layer: Literal["above traces", "below traces"] | None
    linecolor: Color | None
    linewidth: SupportsFloat | None
    showgrid: bool | None
    showline: bool | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    tickcolor: Color | None
    tickfont: (
        _go.layout.smith.imaginaryaxis.Tickfont
        | LayoutSmithImaginaryaxisTickfontDict
        | None
    )
    tickformat: str | float | None
    ticklen: SupportsFloat | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    visible: bool | None


LayoutSmithImaginaryaxisTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutSmithRealaxisDict(TypedDict, total=False):
    color: Color | None
    gridcolor: Color | None
    griddash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    gridwidth: SupportsFloat | None
    hoverformat: str | float | None
    labelalias: Any
    layer: Literal["above traces", "below traces"] | None
    linecolor: Color | None
    linewidth: SupportsFloat | None
    showgrid: bool | None
    showline: bool | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    side: Literal["top", "bottom"] | None
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.layout.smith.realaxis.Tickfont | LayoutSmithRealaxisTickfontDict | None
    )
    tickformat: str | float | None
    ticklen: SupportsFloat | None
    tickprefix: str | float | None
    ticks: Literal["top", "bottom", ""] | None
    ticksuffix: str | float | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    visible: bool | None


LayoutSmithRealaxisTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutTemplateDataBarDict(TypedDict, total=False):
    pass


LayoutTemplateDataBarpolarDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataBoxDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataCandlestickDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataCarpetDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataChoroplethDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataChoroplethmapDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataConeDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataContourDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataContourcarpetDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataDensitymapDict: TypeAlias = LayoutTemplateDataBarDict


class LayoutTemplateDataDict(TypedDict, total=False):
    bar: Sequence[_go.layout.template.data.Bar | LayoutTemplateDataBarDict] | None
    barpolar: (
        Sequence[_go.layout.template.data.Barpolar | LayoutTemplateDataBarpolarDict]
        | None
    )
    box: Sequence[_go.layout.template.data.Box | LayoutTemplateDataBoxDict] | None
    candlestick: (
        Sequence[
            _go.layout.template.data.Candlestick | LayoutTemplateDataCandlestickDict
        ]
        | None
    )
    carpet: (
        Sequence[_go.layout.template.data.Carpet | LayoutTemplateDataCarpetDict] | None
    )
    choropleth: (
        Sequence[_go.layout.template.data.Choropleth | LayoutTemplateDataChoroplethDict]
        | None
    )
    choroplethmap: (
        Sequence[
            _go.layout.template.data.Choroplethmap | LayoutTemplateDataChoroplethmapDict
        ]
        | None
    )
    cone: Sequence[_go.layout.template.data.Cone | LayoutTemplateDataConeDict] | None
    contour: (
        Sequence[_go.layout.template.data.Contour | LayoutTemplateDataContourDict]
        | None
    )
    contourcarpet: (
        Sequence[
            _go.layout.template.data.Contourcarpet | LayoutTemplateDataContourcarpetDict
        ]
        | None
    )
    densitymap: (
        Sequence[_go.layout.template.data.Densitymap | LayoutTemplateDataDensitymapDict]
        | None
    )
    funnel: (
        Sequence[_go.layout.template.data.Funnel | LayoutTemplateDataFunnelDict] | None
    )
    funnelarea: (
        Sequence[_go.layout.template.data.Funnelarea | LayoutTemplateDataFunnelareaDict]
        | None
    )
    heatmap: (
        Sequence[_go.layout.template.data.Heatmap | LayoutTemplateDataHeatmapDict]
        | None
    )
    histogram2d: (
        Sequence[
            _go.layout.template.data.Histogram2d | LayoutTemplateDataHistogram2dDict
        ]
        | None
    )
    histogram2dcontour: (
        Sequence[
            _go.layout.template.data.Histogram2dContour
            | LayoutTemplateDataHistogram2dContourDict
        ]
        | None
    )
    histogram: (
        Sequence[_go.layout.template.data.Histogram | LayoutTemplateDataHistogramDict]
        | None
    )
    icicle: (
        Sequence[_go.layout.template.data.Icicle | LayoutTemplateDataIcicleDict] | None
    )
    image: Sequence[_go.layout.template.data.Image | LayoutTemplateDataImageDict] | None
    indicator: (
        Sequence[_go.layout.template.data.Indicator | LayoutTemplateDataIndicatorDict]
        | None
    )
    isosurface: (
        Sequence[_go.layout.template.data.Isosurface | LayoutTemplateDataIsosurfaceDict]
        | None
    )
    mesh3d: (
        Sequence[_go.layout.template.data.Mesh3d | LayoutTemplateDataMesh3dDict] | None
    )
    ohlc: Sequence[_go.layout.template.data.Ohlc | LayoutTemplateDataOhlcDict] | None
    parcats: (
        Sequence[_go.layout.template.data.Parcats | LayoutTemplateDataParcatsDict]
        | None
    )
    parcoords: (
        Sequence[_go.layout.template.data.Parcoords | LayoutTemplateDataParcoordsDict]
        | None
    )
    pie: Sequence[_go.layout.template.data.Pie | LayoutTemplateDataPieDict] | None
    quiver: (
        Sequence[_go.layout.template.data.Quiver | LayoutTemplateDataQuiverDict] | None
    )
    sankey: (
        Sequence[_go.layout.template.data.Sankey | LayoutTemplateDataSankeyDict] | None
    )
    scatter3d: (
        Sequence[_go.layout.template.data.Scatter3d | LayoutTemplateDataScatter3dDict]
        | None
    )
    scatter: (
        Sequence[_go.layout.template.data.Scatter | LayoutTemplateDataScatterDict]
        | None
    )
    scattercarpet: (
        Sequence[
            _go.layout.template.data.Scattercarpet | LayoutTemplateDataScattercarpetDict
        ]
        | None
    )
    scattergeo: (
        Sequence[_go.layout.template.data.Scattergeo | LayoutTemplateDataScattergeoDict]
        | None
    )
    scattergl: (
        Sequence[_go.layout.template.data.Scattergl | LayoutTemplateDataScatterglDict]
        | None
    )
    scattermap: (
        Sequence[_go.layout.template.data.Scattermap | LayoutTemplateDataScattermapDict]
        | None
    )
    scatterpolar: (
        Sequence[
            _go.layout.template.data.Scatterpolar | LayoutTemplateDataScatterpolarDict
        ]
        | None
    )
    scatterpolargl: (
        Sequence[
            _go.layout.template.data.Scatterpolargl
            | LayoutTemplateDataScatterpolarglDict
        ]
        | None
    )
    scattersmith: (
        Sequence[
            _go.layout.template.data.Scattersmith | LayoutTemplateDataScattersmithDict
        ]
        | None
    )
    scatterternary: (
        Sequence[
            _go.layout.template.data.Scatterternary
            | LayoutTemplateDataScatterternaryDict
        ]
        | None
    )
    splom: Sequence[_go.layout.template.data.Splom | LayoutTemplateDataSplomDict] | None
    streamtube: (
        Sequence[_go.layout.template.data.Streamtube | LayoutTemplateDataStreamtubeDict]
        | None
    )
    sunburst: (
        Sequence[_go.layout.template.data.Sunburst | LayoutTemplateDataSunburstDict]
        | None
    )
    surface: (
        Sequence[_go.layout.template.data.Surface | LayoutTemplateDataSurfaceDict]
        | None
    )
    table: Sequence[_go.layout.template.data.Table | LayoutTemplateDataTableDict] | None
    treemap: (
        Sequence[_go.layout.template.data.Treemap | LayoutTemplateDataTreemapDict]
        | None
    )
    violin: (
        Sequence[_go.layout.template.data.Violin | LayoutTemplateDataViolinDict] | None
    )
    volume: (
        Sequence[_go.layout.template.data.Volume | LayoutTemplateDataVolumeDict] | None
    )
    waterfall: (
        Sequence[_go.layout.template.data.Waterfall | LayoutTemplateDataWaterfallDict]
        | None
    )


LayoutTemplateDataFunnelDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataFunnelareaDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataHeatmapDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataHistogram2dContourDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataHistogram2dDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataHistogramDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataIcicleDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataImageDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataIndicatorDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataIsosurfaceDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataMesh3dDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataOhlcDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataParcatsDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataParcoordsDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataPieDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataQuiverDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataSankeyDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataScatter3dDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataScatterDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataScattercarpetDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataScattergeoDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataScatterglDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataScattermapDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataScatterpolarDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataScatterpolarglDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataScattersmithDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataScatterternaryDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataSplomDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataStreamtubeDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataSunburstDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataSurfaceDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataTableDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataTreemapDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataViolinDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataVolumeDict: TypeAlias = LayoutTemplateDataBarDict


LayoutTemplateDataWaterfallDict: TypeAlias = LayoutTemplateDataBarDict


class LayoutTemplateDict(TypedDict, total=False):
    data: _go.layout.template.Data | LayoutTemplateDataDict | None
    layout: _go.layout.template.Layout | LayoutTemplateLayoutDict | None


LayoutTemplateLayoutDict: TypeAlias = LayoutTemplateDataBarDict


class LayoutTernaryAaxisDict(TypedDict, total=False):
    color: Color | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    gridcolor: Color | None
    griddash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    gridwidth: SupportsFloat | None
    hoverformat: str | float | None
    labelalias: Any
    layer: Literal["above traces", "below traces"] | None
    linecolor: Color | None
    linewidth: SupportsFloat | None
    min: SupportsFloat | None
    minexponent: SupportsFloat | None
    nticks: int | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showgrid: bool | None
    showline: bool | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.layout.ternary.aaxis.Tickfont | LayoutTernaryAaxisTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.layout.ternary.aaxis.Tickformatstop
        | LayoutTernaryAaxisTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.layout.ternary.aaxis.Tickformatstop
            | LayoutTernaryAaxisTickformatstopDict
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.layout.ternary.aaxis.Title
        | LayoutTernaryAaxisTitleDict
        | str
        | float
        | None
    )
    uirevision: Any


LayoutTernaryAaxisTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutTernaryAaxisTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class LayoutTernaryAaxisTitleDict(TypedDict, total=False):
    font: _go.layout.ternary.aaxis.title.Font | LayoutTernaryAaxisTitleFontDict | None
    text: str | float | None


LayoutTernaryAaxisTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutTernaryBaxisDict(TypedDict, total=False):
    color: Color | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    gridcolor: Color | None
    griddash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    gridwidth: SupportsFloat | None
    hoverformat: str | float | None
    labelalias: Any
    layer: Literal["above traces", "below traces"] | None
    linecolor: Color | None
    linewidth: SupportsFloat | None
    min: SupportsFloat | None
    minexponent: SupportsFloat | None
    nticks: int | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showgrid: bool | None
    showline: bool | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.layout.ternary.baxis.Tickfont | LayoutTernaryBaxisTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.layout.ternary.baxis.Tickformatstop
        | LayoutTernaryBaxisTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.layout.ternary.baxis.Tickformatstop
            | LayoutTernaryBaxisTickformatstopDict
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.layout.ternary.baxis.Title
        | LayoutTernaryBaxisTitleDict
        | str
        | float
        | None
    )
    uirevision: Any


LayoutTernaryBaxisTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutTernaryBaxisTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class LayoutTernaryBaxisTitleDict(TypedDict, total=False):
    font: _go.layout.ternary.baxis.title.Font | LayoutTernaryBaxisTitleFontDict | None
    text: str | float | None


LayoutTernaryBaxisTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutTernaryCaxisDict(TypedDict, total=False):
    color: Color | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    gridcolor: Color | None
    griddash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    gridwidth: SupportsFloat | None
    hoverformat: str | float | None
    labelalias: Any
    layer: Literal["above traces", "below traces"] | None
    linecolor: Color | None
    linewidth: SupportsFloat | None
    min: SupportsFloat | None
    minexponent: SupportsFloat | None
    nticks: int | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showgrid: bool | None
    showline: bool | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.layout.ternary.caxis.Tickfont | LayoutTernaryCaxisTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.layout.ternary.caxis.Tickformatstop
        | LayoutTernaryCaxisTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.layout.ternary.caxis.Tickformatstop
            | LayoutTernaryCaxisTickformatstopDict
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.layout.ternary.caxis.Title
        | LayoutTernaryCaxisTitleDict
        | str
        | float
        | None
    )
    uirevision: Any


LayoutTernaryCaxisTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutTernaryCaxisTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class LayoutTernaryCaxisTitleDict(TypedDict, total=False):
    font: _go.layout.ternary.caxis.title.Font | LayoutTernaryCaxisTitleFontDict | None
    text: str | float | None


LayoutTernaryCaxisTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutTernaryDict(TypedDict, total=False):
    aaxis: _go.layout.ternary.Aaxis | LayoutTernaryAaxisDict | None
    baxis: _go.layout.ternary.Baxis | LayoutTernaryBaxisDict | None
    bgcolor: Color | None
    caxis: _go.layout.ternary.Caxis | LayoutTernaryCaxisDict | None
    domain: _go.layout.ternary.Domain | LayoutTernaryDomainDict | None
    sum: SupportsFloat | None
    uirevision: Any


LayoutTernaryDomainDict: TypeAlias = FunnelareaDomainDict


class LayoutTitleDict(TypedDict, total=False):
    automargin: bool | None
    font: _go.layout.title.Font | LayoutTitleFontDict | None
    pad: _go.layout.title.Pad | LayoutTitlePadDict | None
    subtitle: _go.layout.title.Subtitle | LayoutTitleSubtitleDict | None
    text: str | float | None
    x: SupportsFloat | None
    xanchor: Literal["auto", "left", "center", "right"] | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["auto", "top", "middle", "bottom"] | None
    yref: Literal["container", "paper"] | None


LayoutTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutTitlePadDict: TypeAlias = LayoutSliderPadDict


class LayoutTitleSubtitleDict(TypedDict, total=False):
    font: _go.layout.title.subtitle.Font | LayoutTitleSubtitleFontDict | None
    text: str | float | None


LayoutTitleSubtitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutTransitionDict(TypedDict, total=False):
    duration: SupportsFloat | None
    easing: (
        Literal[
            "linear",
            "quad",
            "cubic",
            "sin",
            "exp",
            "circle",
            "elastic",
            "back",
            "bounce",
            "linear-in",
            "quad-in",
            "cubic-in",
            "sin-in",
            "exp-in",
            "circle-in",
            "elastic-in",
            "back-in",
            "bounce-in",
            "linear-out",
            "quad-out",
            "cubic-out",
            "sin-out",
            "exp-out",
            "circle-out",
            "elastic-out",
            "back-out",
            "bounce-out",
            "linear-in-out",
            "quad-in-out",
            "cubic-in-out",
            "sin-in-out",
            "exp-in-out",
            "circle-in-out",
            "elastic-in-out",
            "back-in-out",
            "bounce-in-out",
        ]
        | None
    )
    ordering: Literal["layout first", "traces first"] | None


class LayoutUniformtextDict(TypedDict, total=False):
    minsize: SupportsFloat | None
    mode: Literal[False, "hide", "show"] | None


class LayoutUpdatemenuButtonDict(TypedDict, total=False):
    args2: ArrayLike[Any] | None
    args: ArrayLike[Any] | None
    execute: bool | None
    label: str | float | None
    method: Literal["restyle", "relayout", "animate", "update", "skip"] | None
    name: str | float | None
    templateitemname: str | float | None
    visible: bool | None


class LayoutUpdatemenuDict(TypedDict, total=False):
    active: int | None
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    buttondefaults: _go.layout.updatemenu.Button | LayoutUpdatemenuButtonDict | None
    buttons: Sequence[_go.layout.updatemenu.Button | LayoutUpdatemenuButtonDict] | None
    direction: Literal["left", "right", "up", "down"] | None
    font: _go.layout.updatemenu.Font | LayoutUpdatemenuFontDict | None
    name: str | float | None
    pad: _go.layout.updatemenu.Pad | LayoutUpdatemenuPadDict | None
    showactive: bool | None
    templateitemname: str | float | None
    type: Literal["dropdown", "buttons"] | None
    visible: bool | None
    x: SupportsFloat | None
    xanchor: Literal["auto", "left", "center", "right"] | None
    y: SupportsFloat | None
    yanchor: Literal["auto", "top", "middle", "bottom"] | None


LayoutUpdatemenuFontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutUpdatemenuPadDict: TypeAlias = LayoutSliderPadDict


LayoutXAxisAutorangeoptionsDict: TypeAlias = LayoutPolarRadialAxisAutorangeoptionsDict


class LayoutXAxisDict(TypedDict, total=False):
    anchor: Literal["free"] | str | None
    automargin: (
        Literal["height", "width", "left", "right", "top", "bottom", True, False]
        | str
        | None
    )
    autorange: (
        Literal[True, False, "reversed", "min reversed", "max reversed", "min", "max"]
        | None
    )
    autorangeoptions: (
        _go.layout.xaxis.Autorangeoptions | LayoutXAxisAutorangeoptionsDict | None
    )
    autotickangles: ArrayLike[SupportsFloat] | None
    autotypenumbers: Literal["convert types", "strict"] | None
    calendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    categoryarray: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    categoryorder: (
        Literal[
            "trace",
            "category ascending",
            "category descending",
            "array",
            "total ascending",
            "total descending",
            "min ascending",
            "min descending",
            "max ascending",
            "max descending",
            "sum ascending",
            "sum descending",
            "mean ascending",
            "mean descending",
            "geometric mean ascending",
            "geometric mean descending",
            "median ascending",
            "median descending",
        ]
        | None
    )
    color: Color | None
    constrain: Literal["range", "domain"] | None
    constraintoward: (
        Literal["left", "center", "right", "top", "middle", "bottom"] | None
    )
    dividercolor: Color | None
    dividerwidth: SupportsFloat | None
    domain: ArrayLike[SupportsFloat] | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    fixedrange: bool | None
    gridcolor: Color | None
    griddash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    gridwidth: SupportsFloat | None
    hoverformat: str | float | None
    insiderange: ArrayLike[Any] | None
    labelalias: Any
    layer: Literal["above traces", "below traces"] | None
    linecolor: Color | None
    linewidth: SupportsFloat | None
    matches: str | None
    maxallowed: Any
    minallowed: Any
    minexponent: SupportsFloat | None
    minor: _go.layout.xaxis.Minor | LayoutXAxisMinorDict | None
    minorloglabels: Literal["small digits", "complete", "none"] | None
    mirror: Literal[True, "ticks", False, "all", "allticks"] | None
    modebardisable: Literal["autoscale", "zoominout", "none"] | str | None
    nticks: int | None
    overlaying: Literal["free"] | str | None
    position: SupportsFloat | None
    range: ArrayLike[Any] | None
    rangebreakdefaults: _go.layout.xaxis.Rangebreak | LayoutXAxisRangebreakDict | None
    rangebreaks: (
        Sequence[_go.layout.xaxis.Rangebreak | LayoutXAxisRangebreakDict] | None
    )
    rangemode: Literal["normal", "tozero", "nonnegative"] | None
    rangeselector: _go.layout.xaxis.Rangeselector | LayoutXAxisRangeselectorDict | None
    rangeslider: _go.layout.xaxis.Rangeslider | LayoutXAxisRangesliderDict | None
    scaleanchor: Literal[False] | str | None
    scaleratio: SupportsFloat | None
    separatethousands: bool | None
    showdividers: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showgrid: bool | None
    showline: bool | None
    showspikes: bool | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    side: Literal["top", "bottom", "left", "right"] | None
    spikecolor: Color | None
    spikedash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    spikemode: Literal["toaxis", "across", "marker"] | str | None
    spikesnap: Literal["data", "cursor", "hovered data"] | None
    spikethickness: SupportsFloat | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.layout.xaxis.Tickfont | LayoutXAxisTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.layout.xaxis.Tickformatstop | LayoutXAxisTickformatstopDict | None
    )
    tickformatstops: (
        Sequence[_go.layout.xaxis.Tickformatstop | LayoutXAxisTickformatstopDict] | None
    )
    ticklabelindex: int | ArrayLike[int] | None
    ticklabelmode: Literal["instant", "period"] | None
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelshift: int | None
    ticklabelstandoff: int | None
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array", "sync"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    tickson: Literal["labels", "boundaries"] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: _go.layout.xaxis.Title | LayoutXAxisTitleDict | str | float | None
    type: Literal["-", "linear", "log", "date", "category", "multicategory"] | None
    uirevision: Any
    unifiedhovertitle: (
        _go.layout.xaxis.Unifiedhovertitle | LayoutXAxisUnifiedhovertitleDict | None
    )
    visible: bool | None
    zeroline: bool | None
    zerolinecolor: Color | None
    zerolinelayer: Literal["above traces", "below traces"] | None
    zerolinewidth: SupportsFloat | None


class LayoutXAxisMinorDict(TypedDict, total=False):
    dtick: Any
    gridcolor: Color | None
    griddash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    gridwidth: SupportsFloat | None
    nticks: int | None
    showgrid: bool | None
    tick0: Any
    tickcolor: Color | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    ticks: Literal["outside", "inside", ""] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None


class LayoutXAxisRangebreakDict(TypedDict, total=False):
    bounds: ArrayLike[Any] | None
    dvalue: SupportsFloat | None
    enabled: bool | None
    name: str | float | None
    pattern: Literal["day of week", "hour", ""] | None
    templateitemname: str | float | None
    values: ArrayLike[Any] | None


class LayoutXAxisRangeselectorButtonDict(TypedDict, total=False):
    count: SupportsFloat | None
    label: str | float | None
    name: str | float | None
    step: Literal["month", "year", "day", "hour", "minute", "second", "all"] | None
    stepmode: Literal["backward", "todate"] | None
    templateitemname: str | float | None
    visible: bool | None


class LayoutXAxisRangeselectorDict(TypedDict, total=False):
    activecolor: Color | None
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    buttondefaults: (
        _go.layout.xaxis.rangeselector.Button
        | LayoutXAxisRangeselectorButtonDict
        | None
    )
    buttons: (
        Sequence[
            _go.layout.xaxis.rangeselector.Button | LayoutXAxisRangeselectorButtonDict
        ]
        | None
    )
    font: _go.layout.xaxis.rangeselector.Font | LayoutXAxisRangeselectorFontDict | None
    visible: bool | None
    x: SupportsFloat | None
    xanchor: Literal["auto", "left", "center", "right"] | None
    y: SupportsFloat | None
    yanchor: Literal["auto", "top", "middle", "bottom"] | None


LayoutXAxisRangeselectorFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutXAxisRangesliderDict(
    TypedDict,
    total=False,
    extra_items="_go.layout.xaxis.rangeslider.YAxis | LayoutXAxisRangesliderYAxisDict | None",
):
    autorange: bool | None
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: int | None
    range: ArrayLike[Any] | None
    thickness: SupportsFloat | None
    visible: bool | None
    yaxis2: _go.layout.xaxis.rangeslider.YAxis | LayoutXAxisRangesliderYAxisDict | None
    yaxis3: _go.layout.xaxis.rangeslider.YAxis | LayoutXAxisRangesliderYAxisDict | None
    yaxis4: _go.layout.xaxis.rangeslider.YAxis | LayoutXAxisRangesliderYAxisDict | None
    yaxis5: _go.layout.xaxis.rangeslider.YAxis | LayoutXAxisRangesliderYAxisDict | None
    yaxis: _go.layout.xaxis.rangeslider.YAxis | LayoutXAxisRangesliderYAxisDict | None


class LayoutXAxisRangesliderYAxisDict(TypedDict, total=False):
    range: ArrayLike[Any] | None
    rangemode: Literal["auto", "fixed", "match"] | None


LayoutXAxisTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutXAxisTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class LayoutXAxisTitleDict(TypedDict, total=False):
    font: _go.layout.xaxis.title.Font | LayoutXAxisTitleFontDict | None
    standoff: SupportsFloat | None
    text: str | float | None


LayoutXAxisTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class LayoutXAxisUnifiedhovertitleDict(TypedDict, total=False):
    text: str | float | None


LayoutYAxisAutorangeoptionsDict: TypeAlias = LayoutPolarRadialAxisAutorangeoptionsDict


class LayoutYAxisDict(TypedDict, total=False):
    anchor: Literal["free"] | str | None
    automargin: (
        Literal["height", "width", "left", "right", "top", "bottom", True, False]
        | str
        | None
    )
    autorange: (
        Literal[True, False, "reversed", "min reversed", "max reversed", "min", "max"]
        | None
    )
    autorangeoptions: (
        _go.layout.yaxis.Autorangeoptions | LayoutYAxisAutorangeoptionsDict | None
    )
    autoshift: bool | None
    autotickangles: ArrayLike[SupportsFloat] | None
    autotypenumbers: Literal["convert types", "strict"] | None
    calendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    categoryarray: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    categoryorder: (
        Literal[
            "trace",
            "category ascending",
            "category descending",
            "array",
            "total ascending",
            "total descending",
            "min ascending",
            "min descending",
            "max ascending",
            "max descending",
            "sum ascending",
            "sum descending",
            "mean ascending",
            "mean descending",
            "geometric mean ascending",
            "geometric mean descending",
            "median ascending",
            "median descending",
        ]
        | None
    )
    color: Color | None
    constrain: Literal["range", "domain"] | None
    constraintoward: (
        Literal["left", "center", "right", "top", "middle", "bottom"] | None
    )
    dividercolor: Color | None
    dividerwidth: SupportsFloat | None
    domain: ArrayLike[SupportsFloat] | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    fixedrange: bool | None
    gridcolor: Color | None
    griddash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    gridwidth: SupportsFloat | None
    hoverformat: str | float | None
    insiderange: ArrayLike[Any] | None
    labelalias: Any
    layer: Literal["above traces", "below traces"] | None
    linecolor: Color | None
    linewidth: SupportsFloat | None
    matches: str | None
    maxallowed: Any
    minallowed: Any
    minexponent: SupportsFloat | None
    minor: _go.layout.yaxis.Minor | LayoutYAxisMinorDict | None
    minorloglabels: Literal["small digits", "complete", "none"] | None
    mirror: Literal[True, "ticks", False, "all", "allticks"] | None
    modebardisable: Literal["autoscale", "zoominout", "none"] | str | None
    nticks: int | None
    overlaying: Literal["free"] | str | None
    position: SupportsFloat | None
    range: ArrayLike[Any] | None
    rangebreakdefaults: _go.layout.yaxis.Rangebreak | LayoutYAxisRangebreakDict | None
    rangebreaks: (
        Sequence[_go.layout.yaxis.Rangebreak | LayoutYAxisRangebreakDict] | None
    )
    rangemode: Literal["normal", "tozero", "nonnegative"] | None
    scaleanchor: Literal[False] | str | None
    scaleratio: SupportsFloat | None
    separatethousands: bool | None
    shift: SupportsFloat | None
    showdividers: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showgrid: bool | None
    showline: bool | None
    showspikes: bool | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    side: Literal["top", "bottom", "left", "right"] | None
    spikecolor: Color | None
    spikedash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    )
    spikemode: Literal["toaxis", "across", "marker"] | str | None
    spikesnap: Literal["data", "cursor", "hovered data"] | None
    spikethickness: SupportsFloat | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.layout.yaxis.Tickfont | LayoutYAxisTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.layout.yaxis.Tickformatstop | LayoutYAxisTickformatstopDict | None
    )
    tickformatstops: (
        Sequence[_go.layout.yaxis.Tickformatstop | LayoutYAxisTickformatstopDict] | None
    )
    ticklabelindex: int | ArrayLike[int] | None
    ticklabelmode: Literal["instant", "period"] | None
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelshift: int | None
    ticklabelstandoff: int | None
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array", "sync"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    tickson: Literal["labels", "boundaries"] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: _go.layout.yaxis.Title | LayoutYAxisTitleDict | str | float | None
    type: Literal["-", "linear", "log", "date", "category", "multicategory"] | None
    uirevision: Any
    unifiedhovertitle: (
        _go.layout.yaxis.Unifiedhovertitle | LayoutYAxisUnifiedhovertitleDict | None
    )
    visible: bool | None
    zeroline: bool | None
    zerolinecolor: Color | None
    zerolinelayer: Literal["above traces", "below traces"] | None
    zerolinewidth: SupportsFloat | None


LayoutYAxisMinorDict: TypeAlias = LayoutXAxisMinorDict


LayoutYAxisRangebreakDict: TypeAlias = LayoutXAxisRangebreakDict


LayoutYAxisTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutYAxisTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class LayoutYAxisTitleDict(TypedDict, total=False):
    font: _go.layout.yaxis.title.Font | LayoutYAxisTitleFontDict | None
    standoff: SupportsFloat | None
    text: str | float | None


LayoutYAxisTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


LayoutYAxisUnifiedhovertitleDict: TypeAlias = LayoutXAxisUnifiedhovertitleDict


class Mesh3dColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.mesh3d.colorbar.Tickfont | Mesh3dColorBarTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.mesh3d.colorbar.Tickformatstop | Mesh3dColorBarTickformatstopDict | None
    )
    tickformatstops: (
        Sequence[_go.mesh3d.colorbar.Tickformatstop | Mesh3dColorBarTickformatstopDict]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: _go.mesh3d.colorbar.Title | Mesh3dColorBarTitleDict | str | float | None
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


Mesh3dColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


Mesh3dColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class Mesh3dColorBarTitleDict(TypedDict, total=False):
    font: _go.mesh3d.colorbar.title.Font | Mesh3dColorBarTitleFontDict | None
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


Mesh3dColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


Mesh3dContourDict: TypeAlias = IsosurfaceContourDict


class Mesh3dDict(TypedDict, total=False):
    type: Literal["mesh3d"]
    alphahull: SupportsFloat | None
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | None
    coloraxis: str | None
    colorbar: _go.mesh3d.ColorBar | Mesh3dColorBarDict | None
    colorscale: Colorscale | None
    contour: _go.mesh3d.Contour | Mesh3dContourDict | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    delaunayaxis: Literal["x", "y", "z"] | None
    facecolor: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    flatshading: bool | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.mesh3d.Hoverlabel | Mesh3dHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    i: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    intensity: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    intensitymode: Literal["vertex", "cell"] | None
    j: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    k: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: _go.mesh3d.Legendgrouptitle | Mesh3dLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    lighting: _go.mesh3d.Lighting | Mesh3dLightingDict | None
    lightposition: _go.mesh3d.Lightposition | Mesh3dLightpositionDict | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    reversescale: bool | None
    scene: str | None
    showlegend: bool | None
    showscale: bool | None
    text: str | float | ArrayLike[(str | float)] | None
    uid: str | float | None
    uirevision: Any
    vertexcolor: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    visible: Literal[True, False, "legendonly"] | None
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    xhoverformat: str | float | None
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    ycalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    yhoverformat: str | float | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    zhoverformat: str | float | None


class Mesh3dHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.mesh3d.hoverlabel.Font | Mesh3dHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


Mesh3dHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class Mesh3dLegendgrouptitleDict(TypedDict, total=False):
    font: _go.mesh3d.legendgrouptitle.Font | Mesh3dLegendgrouptitleFontDict | None
    text: str | float | None


Mesh3dLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


Mesh3dLightingDict: TypeAlias = ConeLightingDict


Mesh3dLightpositionDict: TypeAlias = ConeLightpositionDict


class OhlcDecreasingDict(TypedDict, total=False):
    line: _go.ohlc.decreasing.Line | OhlcDecreasingLineDict | None


OhlcDecreasingLineDict: TypeAlias = FunnelConnectorLineDict


class OhlcDict(TypedDict, total=False):
    type: Literal["ohlc"]
    close: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    decreasing: _go.ohlc.Decreasing | OhlcDecreasingDict | None
    high: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.ohlc.Hoverlabel | OhlcHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    increasing: _go.ohlc.Increasing | OhlcIncreasingDict | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: _go.ohlc.Legendgrouptitle | OhlcLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.ohlc.Line | OhlcLineDict | None
    low: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    open: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    selectedpoints: Any
    showlegend: bool | None
    text: str | float | ArrayLike[(str | float)] | None
    tickwidth: SupportsFloat | None
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    xcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    xhoverformat: str | float | None
    xperiod0: Any
    xperiod: Any
    xperiodalignment: Literal["start", "middle", "end"] | None
    yaxis: str | None
    yhoverformat: str | float | None
    zorder: int | None


class OhlcHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.ohlc.hoverlabel.Font | OhlcHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None
    split: bool | None


OhlcHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class OhlcIncreasingDict(TypedDict, total=False):
    line: _go.ohlc.increasing.Line | OhlcIncreasingLineDict | None


OhlcIncreasingLineDict: TypeAlias = FunnelConnectorLineDict


class OhlcLegendgrouptitleDict(TypedDict, total=False):
    font: _go.ohlc.legendgrouptitle.Font | OhlcLegendgrouptitleFontDict | None
    text: str | float | None


OhlcLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class OhlcLineDict(TypedDict, total=False):
    dash: Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    width: SupportsFloat | None


class ParcatsDict(TypedDict, total=False):
    type: Literal["parcats"]
    arrangement: Literal["perpendicular", "freeform", "fixed"] | None
    bundlecolors: bool | None
    counts: SupportsFloat | ArrayLike[SupportsFloat] | None
    dimensiondefaults: _go.parcats.Dimension | ParcatsDimensionDict | None
    dimensions: Sequence[_go.parcats.Dimension | ParcatsDimensionDict] | None
    domain: _go.parcats.Domain | ParcatsDomainDict | None
    hoverinfo: Literal["count", "probability", "all", "none", "skip"] | str | None
    hoveron: Literal["category", "color", "dimension"] | None
    hovertemplate: str | float | None
    hovertemplatefallback: Any
    labelfont: _go.parcats.Labelfont | ParcatsLabelfontDict | None
    legendgrouptitle: _go.parcats.Legendgrouptitle | ParcatsLegendgrouptitleDict | None
    legendwidth: SupportsFloat | None
    line: _go.parcats.Line | ParcatsLineDict | None
    meta: Any
    name: str | float | None
    sortpaths: Literal["forward", "backward"] | None
    tickfont: _go.parcats.Tickfont | ParcatsTickfontDict | None
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None


class ParcatsDimensionDict(TypedDict, total=False):
    categoryarray: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    categoryorder: (
        Literal["trace", "category ascending", "category descending", "array"] | None
    )
    displayindex: int | None
    label: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    values: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    visible: bool | None


ParcatsDomainDict: TypeAlias = FunnelareaDomainDict


ParcatsLabelfontDict: TypeAlias = BarLegendgrouptitleFontDict


class ParcatsLegendgrouptitleDict(TypedDict, total=False):
    font: _go.parcats.legendgrouptitle.Font | ParcatsLegendgrouptitleFontDict | None
    text: str | float | None


ParcatsLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ParcatsLineColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.parcats.line.colorbar.Tickfont | ParcatsLineColorBarTickfontDict | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.parcats.line.colorbar.Tickformatstop
        | ParcatsLineColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.parcats.line.colorbar.Tickformatstop
            | ParcatsLineColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.parcats.line.colorbar.Title
        | ParcatsLineColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ParcatsLineColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ParcatsLineColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class ParcatsLineColorBarTitleDict(TypedDict, total=False):
    font: _go.parcats.line.colorbar.title.Font | ParcatsLineColorBarTitleFontDict | None
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ParcatsLineColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ParcatsLineDict(TypedDict, total=False):
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.parcats.line.ColorBar | ParcatsLineColorBarDict | None
    colorscale: Colorscale | None
    hovertemplate: str | float | None
    hovertemplatefallback: Any
    reversescale: bool | None
    shape: Literal["linear", "hspline"] | None
    showscale: bool | None


ParcatsTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


class ParcoordsDict(TypedDict, total=False):
    type: Literal["parcoords"]
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    dimensiondefaults: _go.parcoords.Dimension | ParcoordsDimensionDict | None
    dimensions: Sequence[_go.parcoords.Dimension | ParcoordsDimensionDict] | None
    domain: _go.parcoords.Domain | ParcoordsDomainDict | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    labelangle: SupportsFloat | None
    labelfont: _go.parcoords.Labelfont | ParcoordsLabelfontDict | None
    labelside: Literal["top", "bottom"] | None
    legend: str | None
    legendgrouptitle: (
        _go.parcoords.Legendgrouptitle | ParcoordsLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.parcoords.Line | ParcoordsLineDict | None
    meta: Any
    name: str | float | None
    rangefont: _go.parcoords.Rangefont | ParcoordsRangefontDict | None
    tickfont: _go.parcoords.Tickfont | ParcoordsTickfontDict | None
    uid: str | float | None
    uirevision: Any
    unselected: _go.parcoords.Unselected | ParcoordsUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None


class ParcoordsDimensionDict(TypedDict, total=False):
    constraintrange: ArrayLike[Any] | ArrayLike[ArrayLike[Any]] | None
    label: str | float | None
    multiselect: bool | None
    name: str | float | None
    range: ArrayLike[SupportsFloat] | None
    templateitemname: str | float | None
    tickformat: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    values: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    visible: bool | None


ParcoordsDomainDict: TypeAlias = FunnelareaDomainDict


ParcoordsLabelfontDict: TypeAlias = BarLegendgrouptitleFontDict


class ParcoordsLegendgrouptitleDict(TypedDict, total=False):
    font: _go.parcoords.legendgrouptitle.Font | ParcoordsLegendgrouptitleFontDict | None
    text: str | float | None


ParcoordsLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ParcoordsLineColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.parcoords.line.colorbar.Tickfont | ParcoordsLineColorBarTickfontDict | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.parcoords.line.colorbar.Tickformatstop
        | ParcoordsLineColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.parcoords.line.colorbar.Tickformatstop
            | ParcoordsLineColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.parcoords.line.colorbar.Title
        | ParcoordsLineColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ParcoordsLineColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ParcoordsLineColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class ParcoordsLineColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.parcoords.line.colorbar.title.Font
        | ParcoordsLineColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ParcoordsLineColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ParcoordsLineDict(TypedDict, total=False):
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.parcoords.line.ColorBar | ParcoordsLineColorBarDict | None
    colorscale: Colorscale | None
    reversescale: bool | None
    showscale: bool | None


ParcoordsRangefontDict: TypeAlias = BarLegendgrouptitleFontDict


ParcoordsTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


class ParcoordsUnselectedDict(TypedDict, total=False):
    line: _go.parcoords.unselected.Line | ParcoordsUnselectedLineDict | None


ParcoordsUnselectedLineDict: TypeAlias = BarSelectedMarkerDict


class PieDict(TypedDict, total=False):
    type: Literal["pie"]
    automargin: bool | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    direction: Literal["clockwise", "counterclockwise"] | None
    dlabel: SupportsFloat | None
    domain: _go.pie.Domain | PieDomainDict | None
    hole: SupportsFloat | None
    hoverinfo: (
        Literal["label", "text", "value", "percent", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (
                Literal[
                    "label", "text", "value", "percent", "name", "all", "none", "skip"
                ]
                | str
            )
        ]
        | None
    )
    hoverlabel: _go.pie.Hoverlabel | PieHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    insidetextfont: _go.pie.Insidetextfont | PieInsidetextfontDict | None
    insidetextorientation: Literal["horizontal", "radial", "tangential", "auto"] | None
    label0: SupportsFloat | None
    labels: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | ArrayLike[str] | None
    legendgroup: str | float | None
    legendgrouptitle: _go.pie.Legendgrouptitle | PieLegendgrouptitleDict | None
    legendrank: SupportsFloat | ArrayLike[SupportsFloat] | None
    legendwidth: SupportsFloat | None
    marker: _go.pie.Marker | PieMarkerDict | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    outsidetextfont: _go.pie.Outsidetextfont | PieOutsidetextfontDict | None
    pull: SupportsFloat | ArrayLike[SupportsFloat] | None
    rotation: SupportsFloat | None
    scalegroup: str | float | None
    showlegend: bool | ArrayLike[bool] | None
    sort: bool | None
    text: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    textfont: _go.pie.Textfont | PieTextfontDict | None
    textinfo: Literal["label", "text", "value", "percent", "none"] | str | None
    textposition: (
        Literal["inside", "outside", "auto", "none"]
        | ArrayLike[Literal["inside", "outside", "auto", "none"]]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    title: _go.pie.Title | PieTitleDict | str | float | None
    uid: str | float | None
    uirevision: Any
    values: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    visible: Literal[True, False, "legendonly"] | None


PieDomainDict: TypeAlias = FunnelareaDomainDict


class PieHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.pie.hoverlabel.Font | PieHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


PieHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


PieInsidetextfontDict: TypeAlias = BarHoverlabelFontDict


class PieLegendgrouptitleDict(TypedDict, total=False):
    font: _go.pie.legendgrouptitle.Font | PieLegendgrouptitleFontDict | None
    text: str | float | None


PieLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class PieMarkerDict(TypedDict, total=False):
    colors: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    line: _go.pie.marker.Line | PieMarkerLineDict | None
    pattern: _go.pie.marker.Pattern | PieMarkerPatternDict | None


PieMarkerLineDict: TypeAlias = ChoroplethMarkerLineDict


PieMarkerPatternDict: TypeAlias = BarMarkerPatternDict


PieOutsidetextfontDict: TypeAlias = BarHoverlabelFontDict


PieTextfontDict: TypeAlias = BarHoverlabelFontDict


class PieTitleDict(TypedDict, total=False):
    font: _go.pie.title.Font | PieTitleFontDict | None
    position: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle center",
            "bottom left",
            "bottom center",
            "bottom right",
        ]
        | None
    )
    text: str | float | None


PieTitleFontDict: TypeAlias = BarHoverlabelFontDict


class QuiverDict(TypedDict, total=False):
    type: Literal["quiver"]
    anchor: Literal["tip", "tail", "center"] | None
    arrowref: Literal["paper", "data"] | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    dx: SupportsFloat | None
    dy: SupportsFloat | None
    hoverinfo: (
        Literal["x", "y", "u", "v", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "u", "v", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.quiver.Hoverlabel | QuiverHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: _go.quiver.Legendgrouptitle | QuiverLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    lengthfactor: SupportsFloat | None
    lengthmode: Literal["scaled", "raw"] | None
    marker: _go.quiver.Marker | QuiverMarkerDict | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    selected: _go.quiver.Selected | QuiverSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    text: str | float | ArrayLike[(str | float)] | None
    textfont: _go.quiver.Textfont | QuiverTextfontDict | None
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
        ]
        | ArrayLike[
            Literal[
                "top left",
                "top center",
                "top right",
                "middle left",
                "middle center",
                "middle right",
                "bottom left",
                "bottom center",
                "bottom right",
            ]
        ]
        | None
    )
    u: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    uhoverformat: str | float | None
    uid: str | float | None
    uirevision: Any
    unselected: _go.quiver.Unselected | QuiverUnselectedDict | None
    v: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    vhoverformat: str | float | None
    visible: Literal[True, False, "legendonly"] | None
    x0: Any
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    xhoverformat: str | float | None
    y0: Any
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yaxis: str | None
    yhoverformat: str | float | None


class QuiverHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.quiver.hoverlabel.Font | QuiverHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


QuiverHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class QuiverLegendgrouptitleDict(TypedDict, total=False):
    font: _go.quiver.legendgrouptitle.Font | QuiverLegendgrouptitleFontDict | None
    text: str | float | None


QuiverLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class QuiverMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.quiver.marker.colorbar.Tickfont | QuiverMarkerColorBarTickfontDict | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.quiver.marker.colorbar.Tickformatstop
        | QuiverMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.quiver.marker.colorbar.Tickformatstop
            | QuiverMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.quiver.marker.colorbar.Title
        | QuiverMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


QuiverMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


QuiverMarkerColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class QuiverMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.quiver.marker.colorbar.title.Font | QuiverMarkerColorBarTitleFontDict | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


QuiverMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class QuiverMarkerDict(TypedDict, total=False):
    arrowsize: SupportsFloat | None
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.quiver.marker.ColorBar | QuiverMarkerColorBarDict | None
    colorscale: Colorscale | None
    line: _go.quiver.marker.Line | QuiverMarkerLineDict | None
    reversescale: bool | None
    showscale: bool | None


QuiverMarkerLineDict: TypeAlias = OhlcLineDict


class QuiverSelectedDict(TypedDict, total=False):
    marker: _go.quiver.selected.Marker | QuiverSelectedMarkerDict | None
    textfont: _go.quiver.selected.Textfont | QuiverSelectedTextfontDict | None


class QuiverSelectedMarkerDict(TypedDict, total=False):
    color: Color | None
    line: _go.quiver.selected.marker.Line | QuiverSelectedMarkerLineDict | None


QuiverSelectedMarkerLineDict: TypeAlias = CandlestickLineDict


QuiverSelectedTextfontDict: TypeAlias = BarSelectedTextfontDict


QuiverTextfontDict: TypeAlias = BarHoverlabelFontDict


class QuiverUnselectedDict(TypedDict, total=False):
    marker: _go.quiver.unselected.Marker | QuiverUnselectedMarkerDict | None
    textfont: _go.quiver.unselected.Textfont | QuiverUnselectedTextfontDict | None


class QuiverUnselectedMarkerDict(TypedDict, total=False):
    color: Color | None
    line: _go.quiver.unselected.marker.Line | QuiverUnselectedMarkerLineDict | None


QuiverUnselectedMarkerLineDict: TypeAlias = CandlestickLineDict


QuiverUnselectedTextfontDict: TypeAlias = BarSelectedTextfontDict


class SankeyDict(TypedDict, total=False):
    type: Literal["sankey"]
    arrangement: Literal["snap", "perpendicular", "freeform", "fixed"] | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    direction: Literal["forward", "reversed"] | None
    domain: _go.sankey.Domain | SankeyDomainDict | None
    hoverinfo: Literal["all", "none", "skip"] | str | None
    hoverlabel: _go.sankey.Hoverlabel | SankeyHoverlabelDict | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgrouptitle: _go.sankey.Legendgrouptitle | SankeyLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    link: _go.sankey.Link | SankeyLinkDict | None
    meta: Any
    name: str | float | None
    node: _go.sankey.Node | SankeyNodeDict | None
    orientation: Literal["v", "h"] | None
    selectedpoints: Any
    textfont: _go.sankey.Textfont | SankeyTextfontDict | None
    uid: str | float | None
    uirevision: Any
    valueformat: str | float | None
    valuesuffix: str | float | None
    visible: Literal[True, False, "legendonly"] | None


SankeyDomainDict: TypeAlias = FunnelareaDomainDict


class SankeyHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.sankey.hoverlabel.Font | SankeyHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


SankeyHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class SankeyLegendgrouptitleDict(TypedDict, total=False):
    font: _go.sankey.legendgrouptitle.Font | SankeyLegendgrouptitleFontDict | None
    text: str | float | None


SankeyLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class SankeyLinkColorscaleDict(TypedDict, total=False):
    cmax: SupportsFloat | None
    cmin: SupportsFloat | None
    colorscale: Colorscale | None
    label: str | float | None
    name: str | float | None
    templateitemname: str | float | None


class SankeyLinkDict(TypedDict, total=False):
    arrowlen: SupportsFloat | None
    color: Color | ArrayLike[Color] | None
    colorscaledefaults: _go.sankey.link.Colorscale | SankeyLinkColorscaleDict | None
    colorscales: Sequence[_go.sankey.link.Colorscale | SankeyLinkColorscaleDict] | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    hovercolor: Color | ArrayLike[Color] | None
    hoverinfo: Literal["all", "none", "skip"] | None
    hoverlabel: _go.sankey.link.Hoverlabel | SankeyLinkHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    label: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    line: _go.sankey.link.Line | SankeyLinkLineDict | None
    sort: Literal["auto", "input"] | None
    source: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    target: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    value: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None


class SankeyLinkHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.sankey.link.hoverlabel.Font | SankeyLinkHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


SankeyLinkHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


SankeyLinkLineDict: TypeAlias = ChoroplethMarkerLineDict


class SankeyNodeDict(TypedDict, total=False):
    align: Literal["justify", "left", "right", "center"] | None
    color: Color | ArrayLike[Color] | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    groups: ArrayLike[ArrayLike[SupportsFloat]] | None
    hoverinfo: Literal["all", "none", "skip"] | None
    hoverlabel: _go.sankey.node.Hoverlabel | SankeyNodeHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    label: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    line: _go.sankey.node.Line | SankeyNodeLineDict | None
    pad: SupportsFloat | None
    sort: Literal["auto", "input"] | None
    thickness: SupportsFloat | None
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None


class SankeyNodeHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.sankey.node.hoverlabel.Font | SankeyNodeHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


SankeyNodeHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


SankeyNodeLineDict: TypeAlias = ChoroplethMarkerLineDict


SankeyTextfontDict: TypeAlias = BarLegendgrouptitleFontDict


class Scatter3dDict(TypedDict, total=False):
    type: Literal["scatter3d"]
    connectgaps: bool | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    error_x: _go.scatter3d.ErrorX | Scatter3dErrorXDict | None
    error_y: _go.scatter3d.ErrorY | Scatter3dErrorYDict | None
    error_z: _go.scatter3d.ErrorZ | Scatter3dErrorZDict | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.scatter3d.Hoverlabel | Scatter3dHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.scatter3d.Legendgrouptitle | Scatter3dLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.scatter3d.Line | Scatter3dLineDict | None
    marker: _go.scatter3d.Marker | Scatter3dMarkerDict | None
    meta: Any
    mode: Literal["lines", "markers", "text", "none"] | str | None
    name: str | float | None
    opacity: SupportsFloat | None
    projection: _go.scatter3d.Projection | Scatter3dProjectionDict | None
    scene: str | None
    showlegend: bool | None
    surfaceaxis: Literal[-1, 0, 1, 2] | None
    surfacecolor: Color | None
    text: str | float | ArrayLike[(str | float)] | None
    textfont: _go.scatter3d.Textfont | Scatter3dTextfontDict | None
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
        ]
        | ArrayLike[
            Literal[
                "top left",
                "top center",
                "top right",
                "middle left",
                "middle center",
                "middle right",
                "bottom left",
                "bottom center",
                "bottom right",
            ]
        ]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    xhoverformat: str | float | None
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    ycalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    yhoverformat: str | float | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    zhoverformat: str | float | None


class Scatter3dErrorXDict(TypedDict, total=False):
    array: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    arrayminus: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    color: Color | None
    copy_zstyle: bool | None
    symmetric: bool | None
    thickness: SupportsFloat | None
    traceref: int | None
    tracerefminus: int | None
    type: Literal["percent", "constant", "sqrt", "data"] | None
    value: SupportsFloat | None
    valueminus: SupportsFloat | None
    visible: bool | None
    width: SupportsFloat | None


Scatter3dErrorYDict: TypeAlias = Scatter3dErrorXDict


Scatter3dErrorZDict: TypeAlias = BarErrorYDict


class Scatter3dHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.scatter3d.hoverlabel.Font | Scatter3dHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


Scatter3dHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class Scatter3dLegendgrouptitleDict(TypedDict, total=False):
    font: _go.scatter3d.legendgrouptitle.Font | Scatter3dLegendgrouptitleFontDict | None
    text: str | float | None


Scatter3dLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class Scatter3dLineColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.scatter3d.line.colorbar.Tickfont | Scatter3dLineColorBarTickfontDict | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.scatter3d.line.colorbar.Tickformatstop
        | Scatter3dLineColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.scatter3d.line.colorbar.Tickformatstop
            | Scatter3dLineColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.scatter3d.line.colorbar.Title
        | Scatter3dLineColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


Scatter3dLineColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


Scatter3dLineColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class Scatter3dLineColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.scatter3d.line.colorbar.title.Font
        | Scatter3dLineColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


Scatter3dLineColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class Scatter3dLineDict(TypedDict, total=False):
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.scatter3d.line.ColorBar | Scatter3dLineColorBarDict | None
    colorscale: Colorscale | None
    dash: Literal["dash", "dashdot", "dot", "longdash", "longdashdot", "solid"] | None
    reversescale: bool | None
    showscale: bool | None
    width: SupportsFloat | None


class Scatter3dMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.scatter3d.marker.colorbar.Tickfont
        | Scatter3dMarkerColorBarTickfontDict
        | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.scatter3d.marker.colorbar.Tickformatstop
        | Scatter3dMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.scatter3d.marker.colorbar.Tickformatstop
            | Scatter3dMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.scatter3d.marker.colorbar.Title
        | Scatter3dMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


Scatter3dMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


Scatter3dMarkerColorBarTickformatstopDict: TypeAlias = (
    BarMarkerColorBarTickformatstopDict
)


class Scatter3dMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.scatter3d.marker.colorbar.title.Font
        | Scatter3dMarkerColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


Scatter3dMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class Scatter3dMarkerDict(TypedDict, total=False):
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.scatter3d.marker.ColorBar | Scatter3dMarkerColorBarDict | None
    colorscale: Colorscale | None
    line: _go.scatter3d.marker.Line | Scatter3dMarkerLineDict | None
    opacity: SupportsFloat | None
    reversescale: bool | None
    showscale: bool | None
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    sizemin: SupportsFloat | None
    sizemode: Literal["diameter", "area"] | None
    sizeref: SupportsFloat | None
    symbol: str | float | ArrayLike[(str | float)] | None


class Scatter3dMarkerLineDict(TypedDict, total=False):
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorscale: Colorscale | None
    reversescale: bool | None
    width: SupportsFloat | None


class Scatter3dProjectionDict(TypedDict, total=False):
    x: _go.scatter3d.projection.X | Scatter3dProjectionXDict | None
    y: _go.scatter3d.projection.Y | Scatter3dProjectionYDict | None
    z: _go.scatter3d.projection.Z | Scatter3dProjectionZDict | None


class Scatter3dProjectionXDict(TypedDict, total=False):
    opacity: SupportsFloat | None
    scale: SupportsFloat | None
    show: bool | None


Scatter3dProjectionYDict: TypeAlias = Scatter3dProjectionXDict


Scatter3dProjectionZDict: TypeAlias = Scatter3dProjectionXDict


class Scatter3dTextfontDict(TypedDict, total=False):
    color: Color | ArrayLike[Color] | None
    family: str | ArrayLike[str] | None
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    style: Literal["normal", "italic"] | ArrayLike[Literal["normal", "italic"]] | None
    variant: (
        Literal["normal", "small-caps"]
        | ArrayLike[Literal["normal", "small-caps"]]
        | None
    )
    weight: (
        int
        | Literal["normal", "bold"]
        | ArrayLike[(int | Literal["normal", "bold"])]
        | None
    )


class ScatterDict(TypedDict, total=False):
    type: Literal["scatter"]
    alignmentgroup: str | float | None
    cliponaxis: bool | None
    connectgaps: bool | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    dx: SupportsFloat | None
    dy: SupportsFloat | None
    error_x: _go.scatter.ErrorX | ScatterErrorXDict | None
    error_y: _go.scatter.ErrorY | ScatterErrorYDict | None
    fill: (
        Literal["none", "tozeroy", "tozerox", "tonexty", "tonextx", "toself", "tonext"]
        | None
    )
    fillcolor: Color | None
    fillgradient: _go.scatter.Fillgradient | ScatterFillgradientDict | None
    fillpattern: _go.scatter.Fillpattern | ScatterFillpatternDict | None
    groupnorm: Literal["", "fraction", "percent"] | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.scatter.Hoverlabel | ScatterHoverlabelDict | None
    hoveron: Literal["points", "fills"] | str | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: _go.scatter.Legendgrouptitle | ScatterLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.scatter.Line | ScatterLineDict | None
    marker: _go.scatter.Marker | ScatterMarkerDict | None
    meta: Any
    mode: Literal["lines", "markers", "text", "none"] | str | None
    name: str | float | None
    offsetgroup: str | float | None
    opacity: SupportsFloat | None
    orientation: Literal["v", "h"] | None
    selected: _go.scatter.Selected | ScatterSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    stackgaps: Literal["infer zero", "interpolate"] | None
    stackgroup: str | float | None
    text: str | float | ArrayLike[(str | float)] | None
    textfont: _go.scatter.Textfont | ScatterTextfontDict | None
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
        ]
        | ArrayLike[
            Literal[
                "top left",
                "top center",
                "top right",
                "middle left",
                "middle center",
                "middle right",
                "bottom left",
                "bottom center",
                "bottom right",
            ]
        ]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    uid: str | float | None
    uirevision: Any
    unselected: _go.scatter.Unselected | ScatterUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None
    x0: Any
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    xcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    xhoverformat: str | float | None
    xperiod0: Any
    xperiod: Any
    xperiodalignment: Literal["start", "middle", "end"] | None
    y0: Any
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yaxis: str | None
    ycalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    yhoverformat: str | float | None
    yperiod0: Any
    yperiod: Any
    yperiodalignment: Literal["start", "middle", "end"] | None
    zorder: int | None


ScatterErrorXDict: TypeAlias = BarErrorXDict


ScatterErrorYDict: TypeAlias = BarErrorYDict


class ScatterFillgradientDict(TypedDict, total=False):
    colorscale: Colorscale | None
    start: SupportsFloat | None
    stop: SupportsFloat | None
    type: Literal["radial", "horizontal", "vertical", "none"] | None


ScatterFillpatternDict: TypeAlias = BarMarkerPatternDict


class ScatterHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.scatter.hoverlabel.Font | ScatterHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


ScatterHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class ScatterLegendgrouptitleDict(TypedDict, total=False):
    font: _go.scatter.legendgrouptitle.Font | ScatterLegendgrouptitleFontDict | None
    text: str | float | None


ScatterLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ScatterLineDict(TypedDict, total=False):
    backoff: SupportsFloat | ArrayLike[SupportsFloat] | None
    color: Color | None
    dash: Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    shape: Literal["linear", "spline", "hv", "vh", "hvh", "vhv"] | None
    simplify: bool | None
    smoothing: SupportsFloat | None
    width: SupportsFloat | None


class ScatterMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.scatter.marker.colorbar.Tickfont | ScatterMarkerColorBarTickfontDict | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.scatter.marker.colorbar.Tickformatstop
        | ScatterMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.scatter.marker.colorbar.Tickformatstop
            | ScatterMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.scatter.marker.colorbar.Title
        | ScatterMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ScatterMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ScatterMarkerColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class ScatterMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.scatter.marker.colorbar.title.Font
        | ScatterMarkerColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ScatterMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ScatterMarkerDict(TypedDict, total=False):
    angle: SupportsFloat | ArrayLike[SupportsFloat] | None
    angleref: Literal["previous", "up"] | None
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.scatter.marker.ColorBar | ScatterMarkerColorBarDict | None
    colorscale: Colorscale | None
    gradient: _go.scatter.marker.Gradient | ScatterMarkerGradientDict | None
    line: _go.scatter.marker.Line | ScatterMarkerLineDict | None
    maxdisplayed: SupportsFloat | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None
    reversescale: bool | None
    showscale: bool | None
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    sizemin: SupportsFloat | None
    sizemode: Literal["diameter", "area"] | None
    sizeref: SupportsFloat | None
    standoff: SupportsFloat | ArrayLike[SupportsFloat] | None
    symbol: str | float | ArrayLike[(str | float)] | None


class ScatterMarkerGradientDict(TypedDict, total=False):
    color: Color | ArrayLike[Color] | None
    type: (
        Literal["radial", "horizontal", "vertical", "none"]
        | ArrayLike[Literal["radial", "horizontal", "vertical", "none"]]
        | None
    )


class ScatterMarkerLineDict(TypedDict, total=False):
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorscale: Colorscale | None
    dash: (
        Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"]
        | ArrayLike[
            Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"]
        ]
        | None
    )
    reversescale: bool | None
    width: SupportsFloat | ArrayLike[SupportsFloat] | None


class ScatterSelectedDict(TypedDict, total=False):
    marker: _go.scatter.selected.Marker | ScatterSelectedMarkerDict | None
    textfont: _go.scatter.selected.Textfont | ScatterSelectedTextfontDict | None


ScatterSelectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScatterSelectedTextfontDict: TypeAlias = BarSelectedTextfontDict


ScatterTextfontDict: TypeAlias = BarHoverlabelFontDict


class ScatterUnselectedDict(TypedDict, total=False):
    marker: _go.scatter.unselected.Marker | ScatterUnselectedMarkerDict | None
    textfont: _go.scatter.unselected.Textfont | ScatterUnselectedTextfontDict | None


ScatterUnselectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScatterUnselectedTextfontDict: TypeAlias = BarSelectedTextfontDict


class ScattercarpetDict(TypedDict, total=False):
    type: Literal["scattercarpet"]
    a: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    b: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    carpet: str | float | None
    connectgaps: bool | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    fill: Literal["none", "toself", "tonext"] | None
    fillcolor: Color | None
    hoverinfo: (
        Literal["a", "b", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[(Literal["a", "b", "text", "name", "all", "none", "skip"] | str)]
        | None
    )
    hoverlabel: _go.scattercarpet.Hoverlabel | ScattercarpetHoverlabelDict | None
    hoveron: Literal["points", "fills"] | str | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.scattercarpet.Legendgrouptitle | ScattercarpetLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.scattercarpet.Line | ScattercarpetLineDict | None
    marker: _go.scattercarpet.Marker | ScattercarpetMarkerDict | None
    meta: Any
    mode: Literal["lines", "markers", "text", "none"] | str | None
    name: str | float | None
    opacity: SupportsFloat | None
    selected: _go.scattercarpet.Selected | ScattercarpetSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    text: str | float | ArrayLike[(str | float)] | None
    textfont: _go.scattercarpet.Textfont | ScattercarpetTextfontDict | None
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
        ]
        | ArrayLike[
            Literal[
                "top left",
                "top center",
                "top right",
                "middle left",
                "middle center",
                "middle right",
                "bottom left",
                "bottom center",
                "bottom right",
            ]
        ]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    uid: str | float | None
    uirevision: Any
    unselected: _go.scattercarpet.Unselected | ScattercarpetUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None
    xaxis: str | None
    yaxis: str | None
    zorder: int | None


class ScattercarpetHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.scattercarpet.hoverlabel.Font | ScattercarpetHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


ScattercarpetHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class ScattercarpetLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.scattercarpet.legendgrouptitle.Font
        | ScattercarpetLegendgrouptitleFontDict
        | None
    )
    text: str | float | None


ScattercarpetLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ScattercarpetLineDict(TypedDict, total=False):
    backoff: SupportsFloat | ArrayLike[SupportsFloat] | None
    color: Color | None
    dash: Literal["solid", "dot", "dash", "longdash", "dashdot", "longdashdot"] | None
    shape: Literal["linear", "spline"] | None
    smoothing: SupportsFloat | None
    width: SupportsFloat | None


class ScattercarpetMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.scattercarpet.marker.colorbar.Tickfont
        | ScattercarpetMarkerColorBarTickfontDict
        | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.scattercarpet.marker.colorbar.Tickformatstop
        | ScattercarpetMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.scattercarpet.marker.colorbar.Tickformatstop
            | ScattercarpetMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.scattercarpet.marker.colorbar.Title
        | ScattercarpetMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ScattercarpetMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ScattercarpetMarkerColorBarTickformatstopDict: TypeAlias = (
    BarMarkerColorBarTickformatstopDict
)


class ScattercarpetMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.scattercarpet.marker.colorbar.title.Font
        | ScattercarpetMarkerColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ScattercarpetMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ScattercarpetMarkerDict(TypedDict, total=False):
    angle: SupportsFloat | ArrayLike[SupportsFloat] | None
    angleref: Literal["previous", "up"] | None
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.scattercarpet.marker.ColorBar | ScattercarpetMarkerColorBarDict | None
    colorscale: Colorscale | None
    gradient: _go.scattercarpet.marker.Gradient | ScattercarpetMarkerGradientDict | None
    line: _go.scattercarpet.marker.Line | ScattercarpetMarkerLineDict | None
    maxdisplayed: SupportsFloat | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None
    reversescale: bool | None
    showscale: bool | None
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    sizemin: SupportsFloat | None
    sizemode: Literal["diameter", "area"] | None
    sizeref: SupportsFloat | None
    standoff: SupportsFloat | ArrayLike[SupportsFloat] | None
    symbol: str | float | ArrayLike[(str | float)] | None


ScattercarpetMarkerGradientDict: TypeAlias = ScatterMarkerGradientDict


ScattercarpetMarkerLineDict: TypeAlias = ScatterMarkerLineDict


class ScattercarpetSelectedDict(TypedDict, total=False):
    marker: _go.scattercarpet.selected.Marker | ScattercarpetSelectedMarkerDict | None
    textfont: (
        _go.scattercarpet.selected.Textfont | ScattercarpetSelectedTextfontDict | None
    )


ScattercarpetSelectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScattercarpetSelectedTextfontDict: TypeAlias = BarSelectedTextfontDict


ScattercarpetTextfontDict: TypeAlias = BarHoverlabelFontDict


class ScattercarpetUnselectedDict(TypedDict, total=False):
    marker: (
        _go.scattercarpet.unselected.Marker | ScattercarpetUnselectedMarkerDict | None
    )
    textfont: (
        _go.scattercarpet.unselected.Textfont
        | ScattercarpetUnselectedTextfontDict
        | None
    )


ScattercarpetUnselectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScattercarpetUnselectedTextfontDict: TypeAlias = BarSelectedTextfontDict


class ScattergeoDict(TypedDict, total=False):
    type: Literal["scattergeo"]
    connectgaps: bool | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    featureidkey: str | float | None
    fill: Literal["none", "toself"] | None
    fillcolor: Color | None
    geo: str | None
    geojson: Any
    hoverinfo: (
        Literal["lon", "lat", "location", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (
                Literal["lon", "lat", "location", "text", "name", "all", "none", "skip"]
                | str
            )
        ]
        | None
    )
    hoverlabel: _go.scattergeo.Hoverlabel | ScattergeoHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    lat: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.scattergeo.Legendgrouptitle | ScattergeoLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.scattergeo.Line | ScattergeoLineDict | None
    locationmode: Literal["ISO-3", "USA-states", "country names", "geojson-id"] | None
    locations: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    lon: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    marker: _go.scattergeo.Marker | ScattergeoMarkerDict | None
    meta: Any
    mode: Literal["lines", "markers", "text", "none"] | str | None
    name: str | float | None
    opacity: SupportsFloat | None
    selected: _go.scattergeo.Selected | ScattergeoSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    text: str | float | ArrayLike[(str | float)] | None
    textfont: _go.scattergeo.Textfont | ScattergeoTextfontDict | None
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
        ]
        | ArrayLike[
            Literal[
                "top left",
                "top center",
                "top right",
                "middle left",
                "middle center",
                "middle right",
                "bottom left",
                "bottom center",
                "bottom right",
            ]
        ]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    uid: str | float | None
    uirevision: Any
    unselected: _go.scattergeo.Unselected | ScattergeoUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None


class ScattergeoHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.scattergeo.hoverlabel.Font | ScattergeoHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


ScattergeoHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class ScattergeoLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.scattergeo.legendgrouptitle.Font | ScattergeoLegendgrouptitleFontDict | None
    )
    text: str | float | None


ScattergeoLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


ScattergeoLineDict: TypeAlias = FunnelConnectorLineDict


class ScattergeoMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.scattergeo.marker.colorbar.Tickfont
        | ScattergeoMarkerColorBarTickfontDict
        | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.scattergeo.marker.colorbar.Tickformatstop
        | ScattergeoMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.scattergeo.marker.colorbar.Tickformatstop
            | ScattergeoMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.scattergeo.marker.colorbar.Title
        | ScattergeoMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ScattergeoMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ScattergeoMarkerColorBarTickformatstopDict: TypeAlias = (
    BarMarkerColorBarTickformatstopDict
)


class ScattergeoMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.scattergeo.marker.colorbar.title.Font
        | ScattergeoMarkerColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ScattergeoMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ScattergeoMarkerDict(TypedDict, total=False):
    angle: SupportsFloat | ArrayLike[SupportsFloat] | None
    angleref: Literal["previous", "up", "north"] | None
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.scattergeo.marker.ColorBar | ScattergeoMarkerColorBarDict | None
    colorscale: Colorscale | None
    gradient: _go.scattergeo.marker.Gradient | ScattergeoMarkerGradientDict | None
    line: _go.scattergeo.marker.Line | ScattergeoMarkerLineDict | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None
    reversescale: bool | None
    showscale: bool | None
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    sizemin: SupportsFloat | None
    sizemode: Literal["diameter", "area"] | None
    sizeref: SupportsFloat | None
    standoff: SupportsFloat | ArrayLike[SupportsFloat] | None
    symbol: str | float | ArrayLike[(str | float)] | None


ScattergeoMarkerGradientDict: TypeAlias = ScatterMarkerGradientDict


ScattergeoMarkerLineDict: TypeAlias = ScatterMarkerLineDict


class ScattergeoSelectedDict(TypedDict, total=False):
    marker: _go.scattergeo.selected.Marker | ScattergeoSelectedMarkerDict | None
    textfont: _go.scattergeo.selected.Textfont | ScattergeoSelectedTextfontDict | None


ScattergeoSelectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScattergeoSelectedTextfontDict: TypeAlias = BarSelectedTextfontDict


ScattergeoTextfontDict: TypeAlias = BarHoverlabelFontDict


class ScattergeoUnselectedDict(TypedDict, total=False):
    marker: _go.scattergeo.unselected.Marker | ScattergeoUnselectedMarkerDict | None
    textfont: (
        _go.scattergeo.unselected.Textfont | ScattergeoUnselectedTextfontDict | None
    )


ScattergeoUnselectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScattergeoUnselectedTextfontDict: TypeAlias = BarSelectedTextfontDict


class ScatterglDict(TypedDict, total=False):
    type: Literal["scattergl"]
    connectgaps: bool | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    dx: SupportsFloat | None
    dy: SupportsFloat | None
    error_x: _go.scattergl.ErrorX | ScatterglErrorXDict | None
    error_y: _go.scattergl.ErrorY | ScatterglErrorYDict | None
    fill: (
        Literal["none", "tozeroy", "tozerox", "tonexty", "tonextx", "toself", "tonext"]
        | None
    )
    fillcolor: Color | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.scattergl.Hoverlabel | ScatterglHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.scattergl.Legendgrouptitle | ScatterglLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.scattergl.Line | ScatterglLineDict | None
    marker: _go.scattergl.Marker | ScatterglMarkerDict | None
    meta: Any
    mode: Literal["lines", "markers", "text", "none"] | str | None
    name: str | float | None
    opacity: SupportsFloat | None
    selected: _go.scattergl.Selected | ScatterglSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    text: str | float | ArrayLike[(str | float)] | None
    textfont: _go.scattergl.Textfont | ScatterglTextfontDict | None
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
        ]
        | ArrayLike[
            Literal[
                "top left",
                "top center",
                "top right",
                "middle left",
                "middle center",
                "middle right",
                "bottom left",
                "bottom center",
                "bottom right",
            ]
        ]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    uid: str | float | None
    uirevision: Any
    unselected: _go.scattergl.Unselected | ScatterglUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None
    x0: Any
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    xcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    xhoverformat: str | float | None
    xperiod0: Any
    xperiod: Any
    xperiodalignment: Literal["start", "middle", "end"] | None
    y0: Any
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yaxis: str | None
    ycalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    yhoverformat: str | float | None
    yperiod0: Any
    yperiod: Any
    yperiodalignment: Literal["start", "middle", "end"] | None


ScatterglErrorXDict: TypeAlias = BarErrorXDict


ScatterglErrorYDict: TypeAlias = BarErrorYDict


class ScatterglHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.scattergl.hoverlabel.Font | ScatterglHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


ScatterglHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class ScatterglLegendgrouptitleDict(TypedDict, total=False):
    font: _go.scattergl.legendgrouptitle.Font | ScatterglLegendgrouptitleFontDict | None
    text: str | float | None


ScatterglLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ScatterglLineDict(TypedDict, total=False):
    color: Color | None
    dash: Literal["dash", "dashdot", "dot", "longdash", "longdashdot", "solid"] | None
    shape: Literal["linear", "hv", "vh", "hvh", "vhv"] | None
    width: SupportsFloat | None


class ScatterglMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.scattergl.marker.colorbar.Tickfont
        | ScatterglMarkerColorBarTickfontDict
        | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.scattergl.marker.colorbar.Tickformatstop
        | ScatterglMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.scattergl.marker.colorbar.Tickformatstop
            | ScatterglMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.scattergl.marker.colorbar.Title
        | ScatterglMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ScatterglMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ScatterglMarkerColorBarTickformatstopDict: TypeAlias = (
    BarMarkerColorBarTickformatstopDict
)


class ScatterglMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.scattergl.marker.colorbar.title.Font
        | ScatterglMarkerColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ScatterglMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ScatterglMarkerDict(TypedDict, total=False):
    angle: SupportsFloat | ArrayLike[SupportsFloat] | None
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.scattergl.marker.ColorBar | ScatterglMarkerColorBarDict | None
    colorscale: Colorscale | None
    line: _go.scattergl.marker.Line | ScatterglMarkerLineDict | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None
    reversescale: bool | None
    showscale: bool | None
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    sizemin: SupportsFloat | None
    sizemode: Literal["diameter", "area"] | None
    sizeref: SupportsFloat | None
    symbol: str | float | ArrayLike[(str | float)] | None


ScatterglMarkerLineDict: TypeAlias = BarMarkerLineDict


class ScatterglSelectedDict(TypedDict, total=False):
    marker: _go.scattergl.selected.Marker | ScatterglSelectedMarkerDict | None
    textfont: _go.scattergl.selected.Textfont | ScatterglSelectedTextfontDict | None


ScatterglSelectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScatterglSelectedTextfontDict: TypeAlias = BarSelectedTextfontDict


class ScatterglTextfontDict(TypedDict, total=False):
    color: Color | ArrayLike[Color] | None
    family: str | ArrayLike[str] | None
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    style: Literal["normal", "italic"] | ArrayLike[Literal["normal", "italic"]] | None
    variant: (
        Literal["normal", "small-caps"]
        | ArrayLike[Literal["normal", "small-caps"]]
        | None
    )
    weight: Literal["normal", "bold"] | ArrayLike[Literal["normal", "bold"]] | None


class ScatterglUnselectedDict(TypedDict, total=False):
    marker: _go.scattergl.unselected.Marker | ScatterglUnselectedMarkerDict | None
    textfont: _go.scattergl.unselected.Textfont | ScatterglUnselectedTextfontDict | None


ScatterglUnselectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScatterglUnselectedTextfontDict: TypeAlias = BarSelectedTextfontDict


class ScattermapClusterDict(TypedDict, total=False):
    color: Color | ArrayLike[Color] | None
    enabled: bool | None
    maxzoom: SupportsFloat | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    step: SupportsFloat | ArrayLike[SupportsFloat] | None


class ScattermapDict(TypedDict, total=False):
    type: Literal["scattermap"]
    below: str | float | None
    cluster: _go.scattermap.Cluster | ScattermapClusterDict | None
    connectgaps: bool | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    fill: Literal["none", "toself"] | None
    fillcolor: Color | None
    hoverinfo: (
        Literal["lon", "lat", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["lon", "lat", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.scattermap.Hoverlabel | ScattermapHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    lat: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.scattermap.Legendgrouptitle | ScattermapLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.scattermap.Line | ScattermapLineDict | None
    lon: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    marker: _go.scattermap.Marker | ScattermapMarkerDict | None
    meta: Any
    mode: Literal["lines", "markers", "text", "none"] | str | None
    name: str | float | None
    opacity: SupportsFloat | None
    selected: _go.scattermap.Selected | ScattermapSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    subplot: str | None
    text: str | float | ArrayLike[(str | float)] | None
    textfont: _go.scattermap.Textfont | ScattermapTextfontDict | None
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
        ]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    uid: str | float | None
    uirevision: Any
    unselected: _go.scattermap.Unselected | ScattermapUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None


class ScattermapHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.scattermap.hoverlabel.Font | ScattermapHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


ScattermapHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class ScattermapLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.scattermap.legendgrouptitle.Font | ScattermapLegendgrouptitleFontDict | None
    )
    text: str | float | None


ScattermapLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


ScattermapLineDict: TypeAlias = BoxLineDict


class ScattermapMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.scattermap.marker.colorbar.Tickfont
        | ScattermapMarkerColorBarTickfontDict
        | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.scattermap.marker.colorbar.Tickformatstop
        | ScattermapMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.scattermap.marker.colorbar.Tickformatstop
            | ScattermapMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.scattermap.marker.colorbar.Title
        | ScattermapMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ScattermapMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ScattermapMarkerColorBarTickformatstopDict: TypeAlias = (
    BarMarkerColorBarTickformatstopDict
)


class ScattermapMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.scattermap.marker.colorbar.title.Font
        | ScattermapMarkerColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ScattermapMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ScattermapMarkerDict(TypedDict, total=False):
    allowoverlap: bool | None
    angle: SupportsFloat | ArrayLike[SupportsFloat] | None
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.scattermap.marker.ColorBar | ScattermapMarkerColorBarDict | None
    colorscale: Colorscale | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None
    reversescale: bool | None
    showscale: bool | None
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    sizemin: SupportsFloat | None
    sizemode: Literal["diameter", "area"] | None
    sizeref: SupportsFloat | None
    symbol: str | float | ArrayLike[(str | float)] | None


class ScattermapSelectedDict(TypedDict, total=False):
    marker: _go.scattermap.selected.Marker | ScattermapSelectedMarkerDict | None


ScattermapSelectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScattermapTextfontDict: TypeAlias = LayoutMapLayerSymbolTextfontDict


class ScattermapUnselectedDict(TypedDict, total=False):
    marker: _go.scattermap.unselected.Marker | ScattermapUnselectedMarkerDict | None


ScattermapUnselectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


class ScatterpolarDict(TypedDict, total=False):
    type: Literal["scatterpolar"]
    cliponaxis: bool | None
    connectgaps: bool | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    dr: SupportsFloat | None
    dtheta: SupportsFloat | None
    fill: Literal["none", "toself", "tonext"] | None
    fillcolor: Color | None
    hoverinfo: (
        Literal["r", "theta", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["r", "theta", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.scatterpolar.Hoverlabel | ScatterpolarHoverlabelDict | None
    hoveron: Literal["points", "fills"] | str | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.scatterpolar.Legendgrouptitle | ScatterpolarLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.scatterpolar.Line | ScatterpolarLineDict | None
    marker: _go.scatterpolar.Marker | ScatterpolarMarkerDict | None
    meta: Any
    mode: Literal["lines", "markers", "text", "none"] | str | None
    name: str | float | None
    opacity: SupportsFloat | None
    r0: Any
    r: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    selected: _go.scatterpolar.Selected | ScatterpolarSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    subplot: str | None
    text: str | float | ArrayLike[(str | float)] | None
    textfont: _go.scatterpolar.Textfont | ScatterpolarTextfontDict | None
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
        ]
        | ArrayLike[
            Literal[
                "top left",
                "top center",
                "top right",
                "middle left",
                "middle center",
                "middle right",
                "bottom left",
                "bottom center",
                "bottom right",
            ]
        ]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    theta0: Any
    theta: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    thetaunit: Literal["radians", "degrees", "gradians"] | None
    uid: str | float | None
    uirevision: Any
    unselected: _go.scatterpolar.Unselected | ScatterpolarUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None


class ScatterpolarHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.scatterpolar.hoverlabel.Font | ScatterpolarHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


ScatterpolarHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class ScatterpolarLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.scatterpolar.legendgrouptitle.Font
        | ScatterpolarLegendgrouptitleFontDict
        | None
    )
    text: str | float | None


ScatterpolarLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


ScatterpolarLineDict: TypeAlias = ScattercarpetLineDict


class ScatterpolarMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.scatterpolar.marker.colorbar.Tickfont
        | ScatterpolarMarkerColorBarTickfontDict
        | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.scatterpolar.marker.colorbar.Tickformatstop
        | ScatterpolarMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.scatterpolar.marker.colorbar.Tickformatstop
            | ScatterpolarMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.scatterpolar.marker.colorbar.Title
        | ScatterpolarMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ScatterpolarMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ScatterpolarMarkerColorBarTickformatstopDict: TypeAlias = (
    BarMarkerColorBarTickformatstopDict
)


class ScatterpolarMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.scatterpolar.marker.colorbar.title.Font
        | ScatterpolarMarkerColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ScatterpolarMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ScatterpolarMarkerDict(TypedDict, total=False):
    angle: SupportsFloat | ArrayLike[SupportsFloat] | None
    angleref: Literal["previous", "up"] | None
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.scatterpolar.marker.ColorBar | ScatterpolarMarkerColorBarDict | None
    colorscale: Colorscale | None
    gradient: _go.scatterpolar.marker.Gradient | ScatterpolarMarkerGradientDict | None
    line: _go.scatterpolar.marker.Line | ScatterpolarMarkerLineDict | None
    maxdisplayed: SupportsFloat | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None
    reversescale: bool | None
    showscale: bool | None
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    sizemin: SupportsFloat | None
    sizemode: Literal["diameter", "area"] | None
    sizeref: SupportsFloat | None
    standoff: SupportsFloat | ArrayLike[SupportsFloat] | None
    symbol: str | float | ArrayLike[(str | float)] | None


ScatterpolarMarkerGradientDict: TypeAlias = ScatterMarkerGradientDict


ScatterpolarMarkerLineDict: TypeAlias = ScatterMarkerLineDict


class ScatterpolarSelectedDict(TypedDict, total=False):
    marker: _go.scatterpolar.selected.Marker | ScatterpolarSelectedMarkerDict | None
    textfont: (
        _go.scatterpolar.selected.Textfont | ScatterpolarSelectedTextfontDict | None
    )


ScatterpolarSelectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScatterpolarSelectedTextfontDict: TypeAlias = BarSelectedTextfontDict


ScatterpolarTextfontDict: TypeAlias = BarHoverlabelFontDict


class ScatterpolarUnselectedDict(TypedDict, total=False):
    marker: _go.scatterpolar.unselected.Marker | ScatterpolarUnselectedMarkerDict | None
    textfont: (
        _go.scatterpolar.unselected.Textfont | ScatterpolarUnselectedTextfontDict | None
    )


ScatterpolarUnselectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScatterpolarUnselectedTextfontDict: TypeAlias = BarSelectedTextfontDict


class ScatterpolarglDict(TypedDict, total=False):
    type: Literal["scatterpolargl"]
    connectgaps: bool | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    dr: SupportsFloat | None
    dtheta: SupportsFloat | None
    fill: (
        Literal["none", "tozeroy", "tozerox", "tonexty", "tonextx", "toself", "tonext"]
        | None
    )
    fillcolor: Color | None
    hoverinfo: (
        Literal["r", "theta", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["r", "theta", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.scatterpolargl.Hoverlabel | ScatterpolarglHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.scatterpolargl.Legendgrouptitle | ScatterpolarglLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.scatterpolargl.Line | ScatterpolarglLineDict | None
    marker: _go.scatterpolargl.Marker | ScatterpolarglMarkerDict | None
    meta: Any
    mode: Literal["lines", "markers", "text", "none"] | str | None
    name: str | float | None
    opacity: SupportsFloat | None
    r0: Any
    r: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    selected: _go.scatterpolargl.Selected | ScatterpolarglSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    subplot: str | None
    text: str | float | ArrayLike[(str | float)] | None
    textfont: _go.scatterpolargl.Textfont | ScatterpolarglTextfontDict | None
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
        ]
        | ArrayLike[
            Literal[
                "top left",
                "top center",
                "top right",
                "middle left",
                "middle center",
                "middle right",
                "bottom left",
                "bottom center",
                "bottom right",
            ]
        ]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    theta0: Any
    theta: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    thetaunit: Literal["radians", "degrees", "gradians"] | None
    uid: str | float | None
    uirevision: Any
    unselected: _go.scatterpolargl.Unselected | ScatterpolarglUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None


class ScatterpolarglHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.scatterpolargl.hoverlabel.Font | ScatterpolarglHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


ScatterpolarglHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class ScatterpolarglLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.scatterpolargl.legendgrouptitle.Font
        | ScatterpolarglLegendgrouptitleFontDict
        | None
    )
    text: str | float | None


ScatterpolarglLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ScatterpolarglLineDict(TypedDict, total=False):
    color: Color | None
    dash: Literal["dash", "dashdot", "dot", "longdash", "longdashdot", "solid"] | None
    width: SupportsFloat | None


class ScatterpolarglMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.scatterpolargl.marker.colorbar.Tickfont
        | ScatterpolarglMarkerColorBarTickfontDict
        | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.scatterpolargl.marker.colorbar.Tickformatstop
        | ScatterpolarglMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.scatterpolargl.marker.colorbar.Tickformatstop
            | ScatterpolarglMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.scatterpolargl.marker.colorbar.Title
        | ScatterpolarglMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ScatterpolarglMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ScatterpolarglMarkerColorBarTickformatstopDict: TypeAlias = (
    BarMarkerColorBarTickformatstopDict
)


class ScatterpolarglMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.scatterpolargl.marker.colorbar.title.Font
        | ScatterpolarglMarkerColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ScatterpolarglMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ScatterpolarglMarkerDict(TypedDict, total=False):
    angle: SupportsFloat | ArrayLike[SupportsFloat] | None
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: (
        _go.scatterpolargl.marker.ColorBar | ScatterpolarglMarkerColorBarDict | None
    )
    colorscale: Colorscale | None
    line: _go.scatterpolargl.marker.Line | ScatterpolarglMarkerLineDict | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None
    reversescale: bool | None
    showscale: bool | None
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    sizemin: SupportsFloat | None
    sizemode: Literal["diameter", "area"] | None
    sizeref: SupportsFloat | None
    symbol: str | float | ArrayLike[(str | float)] | None


ScatterpolarglMarkerLineDict: TypeAlias = BarMarkerLineDict


class ScatterpolarglSelectedDict(TypedDict, total=False):
    marker: _go.scatterpolargl.selected.Marker | ScatterpolarglSelectedMarkerDict | None
    textfont: (
        _go.scatterpolargl.selected.Textfont | ScatterpolarglSelectedTextfontDict | None
    )


ScatterpolarglSelectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScatterpolarglSelectedTextfontDict: TypeAlias = BarSelectedTextfontDict


ScatterpolarglTextfontDict: TypeAlias = ScatterglTextfontDict


class ScatterpolarglUnselectedDict(TypedDict, total=False):
    marker: (
        _go.scatterpolargl.unselected.Marker | ScatterpolarglUnselectedMarkerDict | None
    )
    textfont: (
        _go.scatterpolargl.unselected.Textfont
        | ScatterpolarglUnselectedTextfontDict
        | None
    )


ScatterpolarglUnselectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScatterpolarglUnselectedTextfontDict: TypeAlias = BarSelectedTextfontDict


class ScattersmithDict(TypedDict, total=False):
    type: Literal["scattersmith"]
    cliponaxis: bool | None
    connectgaps: bool | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    fill: Literal["none", "toself", "tonext"] | None
    fillcolor: Color | None
    hoverinfo: (
        Literal["real", "imag", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["real", "imag", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.scattersmith.Hoverlabel | ScattersmithHoverlabelDict | None
    hoveron: Literal["points", "fills"] | str | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    imag: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.scattersmith.Legendgrouptitle | ScattersmithLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.scattersmith.Line | ScattersmithLineDict | None
    marker: _go.scattersmith.Marker | ScattersmithMarkerDict | None
    meta: Any
    mode: Literal["lines", "markers", "text", "none"] | str | None
    name: str | float | None
    opacity: SupportsFloat | None
    real: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    selected: _go.scattersmith.Selected | ScattersmithSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    subplot: str | None
    text: str | float | ArrayLike[(str | float)] | None
    textfont: _go.scattersmith.Textfont | ScattersmithTextfontDict | None
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
        ]
        | ArrayLike[
            Literal[
                "top left",
                "top center",
                "top right",
                "middle left",
                "middle center",
                "middle right",
                "bottom left",
                "bottom center",
                "bottom right",
            ]
        ]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    uid: str | float | None
    uirevision: Any
    unselected: _go.scattersmith.Unselected | ScattersmithUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None


class ScattersmithHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.scattersmith.hoverlabel.Font | ScattersmithHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


ScattersmithHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class ScattersmithLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.scattersmith.legendgrouptitle.Font
        | ScattersmithLegendgrouptitleFontDict
        | None
    )
    text: str | float | None


ScattersmithLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


ScattersmithLineDict: TypeAlias = ScattercarpetLineDict


class ScattersmithMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.scattersmith.marker.colorbar.Tickfont
        | ScattersmithMarkerColorBarTickfontDict
        | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.scattersmith.marker.colorbar.Tickformatstop
        | ScattersmithMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.scattersmith.marker.colorbar.Tickformatstop
            | ScattersmithMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.scattersmith.marker.colorbar.Title
        | ScattersmithMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ScattersmithMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ScattersmithMarkerColorBarTickformatstopDict: TypeAlias = (
    BarMarkerColorBarTickformatstopDict
)


class ScattersmithMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.scattersmith.marker.colorbar.title.Font
        | ScattersmithMarkerColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ScattersmithMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ScattersmithMarkerDict(TypedDict, total=False):
    angle: SupportsFloat | ArrayLike[SupportsFloat] | None
    angleref: Literal["previous", "up"] | None
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.scattersmith.marker.ColorBar | ScattersmithMarkerColorBarDict | None
    colorscale: Colorscale | None
    gradient: _go.scattersmith.marker.Gradient | ScattersmithMarkerGradientDict | None
    line: _go.scattersmith.marker.Line | ScattersmithMarkerLineDict | None
    maxdisplayed: SupportsFloat | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None
    reversescale: bool | None
    showscale: bool | None
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    sizemin: SupportsFloat | None
    sizemode: Literal["diameter", "area"] | None
    sizeref: SupportsFloat | None
    standoff: SupportsFloat | ArrayLike[SupportsFloat] | None
    symbol: str | float | ArrayLike[(str | float)] | None


ScattersmithMarkerGradientDict: TypeAlias = ScatterMarkerGradientDict


ScattersmithMarkerLineDict: TypeAlias = ScatterMarkerLineDict


class ScattersmithSelectedDict(TypedDict, total=False):
    marker: _go.scattersmith.selected.Marker | ScattersmithSelectedMarkerDict | None
    textfont: (
        _go.scattersmith.selected.Textfont | ScattersmithSelectedTextfontDict | None
    )


ScattersmithSelectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScattersmithSelectedTextfontDict: TypeAlias = BarSelectedTextfontDict


ScattersmithTextfontDict: TypeAlias = BarHoverlabelFontDict


class ScattersmithUnselectedDict(TypedDict, total=False):
    marker: _go.scattersmith.unselected.Marker | ScattersmithUnselectedMarkerDict | None
    textfont: (
        _go.scattersmith.unselected.Textfont | ScattersmithUnselectedTextfontDict | None
    )


ScattersmithUnselectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScattersmithUnselectedTextfontDict: TypeAlias = BarSelectedTextfontDict


class ScatterternaryDict(TypedDict, total=False):
    type: Literal["scatterternary"]
    a: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    b: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    c: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    cliponaxis: bool | None
    connectgaps: bool | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    fill: Literal["none", "toself", "tonext"] | None
    fillcolor: Color | None
    hoverinfo: (
        Literal["a", "b", "c", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["a", "b", "c", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.scatterternary.Hoverlabel | ScatterternaryHoverlabelDict | None
    hoveron: Literal["points", "fills"] | str | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.scatterternary.Legendgrouptitle | ScatterternaryLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.scatterternary.Line | ScatterternaryLineDict | None
    marker: _go.scatterternary.Marker | ScatterternaryMarkerDict | None
    meta: Any
    mode: Literal["lines", "markers", "text", "none"] | str | None
    name: str | float | None
    opacity: SupportsFloat | None
    selected: _go.scatterternary.Selected | ScatterternarySelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    subplot: str | None
    sum: SupportsFloat | None
    text: str | float | ArrayLike[(str | float)] | None
    textfont: _go.scatterternary.Textfont | ScatterternaryTextfontDict | None
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
        ]
        | ArrayLike[
            Literal[
                "top left",
                "top center",
                "top right",
                "middle left",
                "middle center",
                "middle right",
                "bottom left",
                "bottom center",
                "bottom right",
            ]
        ]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    uid: str | float | None
    uirevision: Any
    unselected: _go.scatterternary.Unselected | ScatterternaryUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None


class ScatterternaryHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.scatterternary.hoverlabel.Font | ScatterternaryHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


ScatterternaryHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class ScatterternaryLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.scatterternary.legendgrouptitle.Font
        | ScatterternaryLegendgrouptitleFontDict
        | None
    )
    text: str | float | None


ScatterternaryLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


ScatterternaryLineDict: TypeAlias = ScattercarpetLineDict


class ScatterternaryMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.scatterternary.marker.colorbar.Tickfont
        | ScatterternaryMarkerColorBarTickfontDict
        | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.scatterternary.marker.colorbar.Tickformatstop
        | ScatterternaryMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.scatterternary.marker.colorbar.Tickformatstop
            | ScatterternaryMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.scatterternary.marker.colorbar.Title
        | ScatterternaryMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


ScatterternaryMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


ScatterternaryMarkerColorBarTickformatstopDict: TypeAlias = (
    BarMarkerColorBarTickformatstopDict
)


class ScatterternaryMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.scatterternary.marker.colorbar.title.Font
        | ScatterternaryMarkerColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


ScatterternaryMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class ScatterternaryMarkerDict(TypedDict, total=False):
    angle: SupportsFloat | ArrayLike[SupportsFloat] | None
    angleref: Literal["previous", "up"] | None
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: (
        _go.scatterternary.marker.ColorBar | ScatterternaryMarkerColorBarDict | None
    )
    colorscale: Colorscale | None
    gradient: (
        _go.scatterternary.marker.Gradient | ScatterternaryMarkerGradientDict | None
    )
    line: _go.scatterternary.marker.Line | ScatterternaryMarkerLineDict | None
    maxdisplayed: SupportsFloat | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None
    reversescale: bool | None
    showscale: bool | None
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    sizemin: SupportsFloat | None
    sizemode: Literal["diameter", "area"] | None
    sizeref: SupportsFloat | None
    standoff: SupportsFloat | ArrayLike[SupportsFloat] | None
    symbol: str | float | ArrayLike[(str | float)] | None


ScatterternaryMarkerGradientDict: TypeAlias = ScatterMarkerGradientDict


ScatterternaryMarkerLineDict: TypeAlias = ScatterMarkerLineDict


class ScatterternarySelectedDict(TypedDict, total=False):
    marker: _go.scatterternary.selected.Marker | ScatterternarySelectedMarkerDict | None
    textfont: (
        _go.scatterternary.selected.Textfont | ScatterternarySelectedTextfontDict | None
    )


ScatterternarySelectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScatterternarySelectedTextfontDict: TypeAlias = BarSelectedTextfontDict


ScatterternaryTextfontDict: TypeAlias = BarHoverlabelFontDict


class ScatterternaryUnselectedDict(TypedDict, total=False):
    marker: (
        _go.scatterternary.unselected.Marker | ScatterternaryUnselectedMarkerDict | None
    )
    textfont: (
        _go.scatterternary.unselected.Textfont
        | ScatterternaryUnselectedTextfontDict
        | None
    )


ScatterternaryUnselectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


ScatterternaryUnselectedTextfontDict: TypeAlias = BarSelectedTextfontDict


class SplomDiagonalDict(TypedDict, total=False):
    visible: bool | None


class SplomDict(TypedDict, total=False):
    type: Literal["splom"]
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    diagonal: _go.splom.Diagonal | SplomDiagonalDict | None
    dimensiondefaults: _go.splom.Dimension | SplomDimensionDict | None
    dimensions: Sequence[_go.splom.Dimension | SplomDimensionDict] | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.splom.Hoverlabel | SplomHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: _go.splom.Legendgrouptitle | SplomLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    marker: _go.splom.Marker | SplomMarkerDict | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    selected: _go.splom.Selected | SplomSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    showlowerhalf: bool | None
    showupperhalf: bool | None
    text: str | float | ArrayLike[(str | float)] | None
    uid: str | float | None
    uirevision: Any
    unselected: _go.splom.Unselected | SplomUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None
    xaxes: ArrayLike[str] | None
    xhoverformat: str | float | None
    yaxes: ArrayLike[str] | None
    yhoverformat: str | float | None


class SplomDimensionAxisDict(TypedDict, total=False):
    matches: bool | None
    type: Literal["linear", "log", "date", "category"] | None


class SplomDimensionDict(TypedDict, total=False):
    axis: _go.splom.dimension.Axis | SplomDimensionAxisDict | None
    label: str | float | None
    name: str | float | None
    templateitemname: str | float | None
    values: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    visible: bool | None


class SplomHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.splom.hoverlabel.Font | SplomHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


SplomHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class SplomLegendgrouptitleDict(TypedDict, total=False):
    font: _go.splom.legendgrouptitle.Font | SplomLegendgrouptitleFontDict | None
    text: str | float | None


SplomLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class SplomMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.splom.marker.colorbar.Tickfont | SplomMarkerColorBarTickfontDict | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.splom.marker.colorbar.Tickformatstop
        | SplomMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.splom.marker.colorbar.Tickformatstop
            | SplomMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.splom.marker.colorbar.Title
        | SplomMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


SplomMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


SplomMarkerColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class SplomMarkerColorBarTitleDict(TypedDict, total=False):
    font: _go.splom.marker.colorbar.title.Font | SplomMarkerColorBarTitleFontDict | None
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


SplomMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class SplomMarkerDict(TypedDict, total=False):
    angle: SupportsFloat | ArrayLike[SupportsFloat] | None
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    color: Color | SupportsFloat | ArrayLike[(Color | SupportsFloat)] | None
    coloraxis: str | None
    colorbar: _go.splom.marker.ColorBar | SplomMarkerColorBarDict | None
    colorscale: Colorscale | None
    line: _go.splom.marker.Line | SplomMarkerLineDict | None
    opacity: SupportsFloat | ArrayLike[SupportsFloat] | None
    reversescale: bool | None
    showscale: bool | None
    size: SupportsFloat | ArrayLike[SupportsFloat] | None
    sizemin: SupportsFloat | None
    sizemode: Literal["diameter", "area"] | None
    sizeref: SupportsFloat | None
    symbol: str | float | ArrayLike[(str | float)] | None


SplomMarkerLineDict: TypeAlias = BarMarkerLineDict


class SplomSelectedDict(TypedDict, total=False):
    marker: _go.splom.selected.Marker | SplomSelectedMarkerDict | None


SplomSelectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


class SplomUnselectedDict(TypedDict, total=False):
    marker: _go.splom.unselected.Marker | SplomUnselectedMarkerDict | None


SplomUnselectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


class StreamtubeColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.streamtube.colorbar.Tickfont | StreamtubeColorBarTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.streamtube.colorbar.Tickformatstop
        | StreamtubeColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.streamtube.colorbar.Tickformatstop
            | StreamtubeColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.streamtube.colorbar.Title | StreamtubeColorBarTitleDict | str | float | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


StreamtubeColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


StreamtubeColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class StreamtubeColorBarTitleDict(TypedDict, total=False):
    font: _go.streamtube.colorbar.title.Font | StreamtubeColorBarTitleFontDict | None
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


StreamtubeColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class StreamtubeDict(TypedDict, total=False):
    type: Literal["streamtube"]
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    coloraxis: str | None
    colorbar: _go.streamtube.ColorBar | StreamtubeColorBarDict | None
    colorscale: Colorscale | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    hoverinfo: (
        Literal[
            "x",
            "y",
            "z",
            "u",
            "v",
            "w",
            "norm",
            "divergence",
            "text",
            "name",
            "all",
            "none",
            "skip",
        ]
        | str
        | ArrayLike[
            (
                Literal[
                    "x",
                    "y",
                    "z",
                    "u",
                    "v",
                    "w",
                    "norm",
                    "divergence",
                    "text",
                    "name",
                    "all",
                    "none",
                    "skip",
                ]
                | str
            )
        ]
        | None
    )
    hoverlabel: _go.streamtube.Hoverlabel | StreamtubeHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.streamtube.Legendgrouptitle | StreamtubeLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    lighting: _go.streamtube.Lighting | StreamtubeLightingDict | None
    lightposition: _go.streamtube.Lightposition | StreamtubeLightpositionDict | None
    maxdisplayed: int | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    reversescale: bool | None
    scene: str | None
    showlegend: bool | None
    showscale: bool | None
    sizeref: SupportsFloat | None
    starts: _go.streamtube.Starts | StreamtubeStartsDict | None
    text: str | float | None
    u: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    uhoverformat: str | float | None
    uid: str | float | None
    uirevision: Any
    v: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    vhoverformat: str | float | None
    visible: Literal[True, False, "legendonly"] | None
    w: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    whoverformat: str | float | None
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xhoverformat: str | float | None
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yhoverformat: str | float | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zhoverformat: str | float | None


class StreamtubeHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.streamtube.hoverlabel.Font | StreamtubeHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


StreamtubeHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class StreamtubeLegendgrouptitleDict(TypedDict, total=False):
    font: (
        _go.streamtube.legendgrouptitle.Font | StreamtubeLegendgrouptitleFontDict | None
    )
    text: str | float | None


StreamtubeLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


StreamtubeLightingDict: TypeAlias = ConeLightingDict


StreamtubeLightpositionDict: TypeAlias = ConeLightpositionDict


class StreamtubeStartsDict(TypedDict, total=False):
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None


class SunburstDict(TypedDict, total=False):
    type: Literal["sunburst"]
    branchvalues: Literal["remainder", "total"] | None
    count: Literal["branches", "leaves"] | str | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    domain: _go.sunburst.Domain | SunburstDomainDict | None
    hoverinfo: (
        Literal[
            "label",
            "text",
            "value",
            "name",
            "current path",
            "percent root",
            "percent entry",
            "percent parent",
            "all",
            "none",
            "skip",
        ]
        | str
        | ArrayLike[
            (
                Literal[
                    "label",
                    "text",
                    "value",
                    "name",
                    "current path",
                    "percent root",
                    "percent entry",
                    "percent parent",
                    "all",
                    "none",
                    "skip",
                ]
                | str
            )
        ]
        | None
    )
    hoverlabel: _go.sunburst.Hoverlabel | SunburstHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    insidetextfont: _go.sunburst.Insidetextfont | SunburstInsidetextfontDict | None
    insidetextorientation: Literal["horizontal", "radial", "tangential", "auto"] | None
    labels: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    leaf: _go.sunburst.Leaf | SunburstLeafDict | None
    legend: str | None
    legendgrouptitle: (
        _go.sunburst.Legendgrouptitle | SunburstLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    level: Any
    marker: _go.sunburst.Marker | SunburstMarkerDict | None
    maxdepth: int | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    outsidetextfont: _go.sunburst.Outsidetextfont | SunburstOutsidetextfontDict | None
    parents: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    root: _go.sunburst.Root | SunburstRootDict | None
    rotation: SupportsFloat | None
    sort: bool | None
    text: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    textfont: _go.sunburst.Textfont | SunburstTextfontDict | None
    textinfo: (
        Literal[
            "label",
            "text",
            "value",
            "current path",
            "percent root",
            "percent entry",
            "percent parent",
            "none",
        ]
        | str
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    uid: str | float | None
    uirevision: Any
    values: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    visible: Literal[True, False, "legendonly"] | None


SunburstDomainDict: TypeAlias = FunnelareaDomainDict


class SunburstHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.sunburst.hoverlabel.Font | SunburstHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


SunburstHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


SunburstInsidetextfontDict: TypeAlias = BarHoverlabelFontDict


SunburstLeafDict: TypeAlias = ChoroplethSelectedMarkerDict


class SunburstLegendgrouptitleDict(TypedDict, total=False):
    font: _go.sunburst.legendgrouptitle.Font | SunburstLegendgrouptitleFontDict | None
    text: str | float | None


SunburstLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class SunburstMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.sunburst.marker.colorbar.Tickfont
        | SunburstMarkerColorBarTickfontDict
        | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.sunburst.marker.colorbar.Tickformatstop
        | SunburstMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.sunburst.marker.colorbar.Tickformatstop
            | SunburstMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.sunburst.marker.colorbar.Title
        | SunburstMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


SunburstMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


SunburstMarkerColorBarTickformatstopDict: TypeAlias = (
    BarMarkerColorBarTickformatstopDict
)


class SunburstMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.sunburst.marker.colorbar.title.Font
        | SunburstMarkerColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


SunburstMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class SunburstMarkerDict(TypedDict, total=False):
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    coloraxis: str | None
    colorbar: _go.sunburst.marker.ColorBar | SunburstMarkerColorBarDict | None
    colors: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    colorscale: Colorscale | None
    line: _go.sunburst.marker.Line | SunburstMarkerLineDict | None
    pattern: _go.sunburst.marker.Pattern | SunburstMarkerPatternDict | None
    reversescale: bool | None
    showscale: bool | None


SunburstMarkerLineDict: TypeAlias = ChoroplethMarkerLineDict


SunburstMarkerPatternDict: TypeAlias = BarMarkerPatternDict


SunburstOutsidetextfontDict: TypeAlias = BarHoverlabelFontDict


SunburstRootDict: TypeAlias = BarSelectedTextfontDict


SunburstTextfontDict: TypeAlias = BarHoverlabelFontDict


class SurfaceColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.surface.colorbar.Tickfont | SurfaceColorBarTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.surface.colorbar.Tickformatstop | SurfaceColorBarTickformatstopDict | None
    )
    tickformatstops: (
        Sequence[
            _go.surface.colorbar.Tickformatstop | SurfaceColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: _go.surface.colorbar.Title | SurfaceColorBarTitleDict | str | float | None
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


SurfaceColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


SurfaceColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class SurfaceColorBarTitleDict(TypedDict, total=False):
    font: _go.surface.colorbar.title.Font | SurfaceColorBarTitleFontDict | None
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


SurfaceColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class SurfaceContoursDict(TypedDict, total=False):
    x: _go.surface.contours.X | SurfaceContoursXDict | None
    y: _go.surface.contours.Y | SurfaceContoursYDict | None
    z: _go.surface.contours.Z | SurfaceContoursZDict | None


class SurfaceContoursXDict(TypedDict, total=False):
    color: Color | None
    end: SupportsFloat | None
    highlight: bool | None
    highlightcolor: Color | None
    highlightwidth: SupportsFloat | None
    project: _go.surface.contours.x.Project | SurfaceContoursXProjectDict | None
    show: bool | None
    size: SupportsFloat | None
    start: SupportsFloat | None
    usecolormap: bool | None
    width: SupportsFloat | None


class SurfaceContoursXProjectDict(TypedDict, total=False):
    x: bool | None
    y: bool | None
    z: bool | None


class SurfaceContoursYDict(TypedDict, total=False):
    color: Color | None
    end: SupportsFloat | None
    highlight: bool | None
    highlightcolor: Color | None
    highlightwidth: SupportsFloat | None
    project: _go.surface.contours.y.Project | SurfaceContoursYProjectDict | None
    show: bool | None
    size: SupportsFloat | None
    start: SupportsFloat | None
    usecolormap: bool | None
    width: SupportsFloat | None


SurfaceContoursYProjectDict: TypeAlias = SurfaceContoursXProjectDict


class SurfaceContoursZDict(TypedDict, total=False):
    color: Color | None
    end: SupportsFloat | None
    highlight: bool | None
    highlightcolor: Color | None
    highlightwidth: SupportsFloat | None
    project: _go.surface.contours.z.Project | SurfaceContoursZProjectDict | None
    show: bool | None
    size: SupportsFloat | None
    start: SupportsFloat | None
    usecolormap: bool | None
    width: SupportsFloat | None


SurfaceContoursZProjectDict: TypeAlias = SurfaceContoursXProjectDict


class SurfaceDict(TypedDict, total=False):
    type: Literal["surface"]
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    coloraxis: str | None
    colorbar: _go.surface.ColorBar | SurfaceColorBarDict | None
    colorscale: Colorscale | None
    connectgaps: bool | None
    contours: _go.surface.Contours | SurfaceContoursDict | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    hidesurface: bool | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.surface.Hoverlabel | SurfaceHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: _go.surface.Legendgrouptitle | SurfaceLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    lighting: _go.surface.Lighting | SurfaceLightingDict | None
    lightposition: _go.surface.Lightposition | SurfaceLightpositionDict | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    opacityscale: Any
    reversescale: bool | None
    scene: str | None
    showlegend: bool | None
    showscale: bool | None
    surfacecolor: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    text: str | float | ArrayLike[(str | float)] | None
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    xhoverformat: str | float | None
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    ycalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    yhoverformat: str | float | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zcalendar: (
        Literal[
            "chinese",
            "coptic",
            "discworld",
            "ethiopian",
            "gregorian",
            "hebrew",
            "islamic",
            "jalali",
            "julian",
            "mayan",
            "nanakshahi",
            "nepali",
            "persian",
            "taiwan",
            "thai",
            "ummalqura",
        ]
        | None
    )
    zhoverformat: str | float | None


class SurfaceHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.surface.hoverlabel.Font | SurfaceHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


SurfaceHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class SurfaceLegendgrouptitleDict(TypedDict, total=False):
    font: _go.surface.legendgrouptitle.Font | SurfaceLegendgrouptitleFontDict | None
    text: str | float | None


SurfaceLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class SurfaceLightingDict(TypedDict, total=False):
    ambient: SupportsFloat | None
    diffuse: SupportsFloat | None
    fresnel: SupportsFloat | None
    roughness: SupportsFloat | None
    specular: SupportsFloat | None


SurfaceLightpositionDict: TypeAlias = ConeLightpositionDict


class TableCellsDict(TypedDict, total=False):
    align: (
        Literal["left", "center", "right"]
        | ArrayLike[Literal["left", "center", "right"]]
        | None
    )
    fill: _go.table.cells.Fill | TableCellsFillDict | None
    font: _go.table.cells.Font | TableCellsFontDict | None
    format: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    height: SupportsFloat | None
    line: _go.table.cells.Line | TableCellsLineDict | None
    prefix: str | float | ArrayLike[(str | float)] | None
    suffix: str | float | ArrayLike[(str | float)] | None
    values: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None


class TableCellsFillDict(TypedDict, total=False):
    color: Color | ArrayLike[Color] | None


TableCellsFontDict: TypeAlias = BarHoverlabelFontDict


TableCellsLineDict: TypeAlias = ChoroplethMarkerLineDict


class TableDict(TypedDict, total=False):
    type: Literal["table"]
    cells: _go.table.Cells | TableCellsDict | None
    columnorder: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    columnwidth: SupportsFloat | ArrayLike[SupportsFloat] | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    domain: _go.table.Domain | TableDomainDict | None
    header: _go.table.Header | TableHeaderDict | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.table.Hoverlabel | TableHoverlabelDict | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgrouptitle: _go.table.Legendgrouptitle | TableLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    meta: Any
    name: str | float | None
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None


TableDomainDict: TypeAlias = FunnelareaDomainDict


class TableHeaderDict(TypedDict, total=False):
    align: (
        Literal["left", "center", "right"]
        | ArrayLike[Literal["left", "center", "right"]]
        | None
    )
    fill: _go.table.header.Fill | TableHeaderFillDict | None
    font: _go.table.header.Font | TableHeaderFontDict | None
    format: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    height: SupportsFloat | None
    line: _go.table.header.Line | TableHeaderLineDict | None
    prefix: str | float | ArrayLike[(str | float)] | None
    suffix: str | float | ArrayLike[(str | float)] | None
    values: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None


TableHeaderFillDict: TypeAlias = TableCellsFillDict


TableHeaderFontDict: TypeAlias = BarHoverlabelFontDict


TableHeaderLineDict: TypeAlias = ChoroplethMarkerLineDict


class TableHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.table.hoverlabel.Font | TableHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


TableHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class TableLegendgrouptitleDict(TypedDict, total=False):
    font: _go.table.legendgrouptitle.Font | TableLegendgrouptitleFontDict | None
    text: str | float | None


TableLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class TreemapDict(TypedDict, total=False):
    type: Literal["treemap"]
    branchvalues: Literal["remainder", "total"] | None
    count: Literal["branches", "leaves"] | str | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    domain: _go.treemap.Domain | TreemapDomainDict | None
    hoverinfo: (
        Literal[
            "label",
            "text",
            "value",
            "name",
            "current path",
            "percent root",
            "percent entry",
            "percent parent",
            "all",
            "none",
            "skip",
        ]
        | str
        | ArrayLike[
            (
                Literal[
                    "label",
                    "text",
                    "value",
                    "name",
                    "current path",
                    "percent root",
                    "percent entry",
                    "percent parent",
                    "all",
                    "none",
                    "skip",
                ]
                | str
            )
        ]
        | None
    )
    hoverlabel: _go.treemap.Hoverlabel | TreemapHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    insidetextfont: _go.treemap.Insidetextfont | TreemapInsidetextfontDict | None
    labels: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    legend: str | None
    legendgrouptitle: _go.treemap.Legendgrouptitle | TreemapLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    level: Any
    marker: _go.treemap.Marker | TreemapMarkerDict | None
    maxdepth: int | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    outsidetextfont: _go.treemap.Outsidetextfont | TreemapOutsidetextfontDict | None
    parents: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    pathbar: _go.treemap.Pathbar | TreemapPathbarDict | None
    root: _go.treemap.Root | TreemapRootDict | None
    sort: bool | None
    text: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    textfont: _go.treemap.Textfont | TreemapTextfontDict | None
    textinfo: (
        Literal[
            "label",
            "text",
            "value",
            "current path",
            "percent root",
            "percent entry",
            "percent parent",
            "none",
        ]
        | str
        | None
    )
    textposition: (
        Literal[
            "top left",
            "top center",
            "top right",
            "middle left",
            "middle center",
            "middle right",
            "bottom left",
            "bottom center",
            "bottom right",
        ]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    tiling: _go.treemap.Tiling | TreemapTilingDict | None
    uid: str | float | None
    uirevision: Any
    values: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    visible: Literal[True, False, "legendonly"] | None


TreemapDomainDict: TypeAlias = FunnelareaDomainDict


class TreemapHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.treemap.hoverlabel.Font | TreemapHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


TreemapHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


TreemapInsidetextfontDict: TypeAlias = BarHoverlabelFontDict


class TreemapLegendgrouptitleDict(TypedDict, total=False):
    font: _go.treemap.legendgrouptitle.Font | TreemapLegendgrouptitleFontDict | None
    text: str | float | None


TreemapLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class TreemapMarkerColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: (
        _go.treemap.marker.colorbar.Tickfont | TreemapMarkerColorBarTickfontDict | None
    )
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.treemap.marker.colorbar.Tickformatstop
        | TreemapMarkerColorBarTickformatstopDict
        | None
    )
    tickformatstops: (
        Sequence[
            _go.treemap.marker.colorbar.Tickformatstop
            | TreemapMarkerColorBarTickformatstopDict
        ]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: (
        _go.treemap.marker.colorbar.Title
        | TreemapMarkerColorBarTitleDict
        | str
        | float
        | None
    )
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


TreemapMarkerColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


TreemapMarkerColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class TreemapMarkerColorBarTitleDict(TypedDict, total=False):
    font: (
        _go.treemap.marker.colorbar.title.Font
        | TreemapMarkerColorBarTitleFontDict
        | None
    )
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


TreemapMarkerColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


class TreemapMarkerDict(TypedDict, total=False):
    autocolorscale: bool | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    coloraxis: str | None
    colorbar: _go.treemap.marker.ColorBar | TreemapMarkerColorBarDict | None
    colors: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    colorscale: Colorscale | None
    cornerradius: SupportsFloat | None
    depthfade: Literal[True, False, "reversed"] | None
    line: _go.treemap.marker.Line | TreemapMarkerLineDict | None
    pad: _go.treemap.marker.Pad | TreemapMarkerPadDict | None
    pattern: _go.treemap.marker.Pattern | TreemapMarkerPatternDict | None
    reversescale: bool | None
    showscale: bool | None


TreemapMarkerLineDict: TypeAlias = ChoroplethMarkerLineDict


TreemapMarkerPadDict: TypeAlias = LayoutSliderPadDict


TreemapMarkerPatternDict: TypeAlias = BarMarkerPatternDict


TreemapOutsidetextfontDict: TypeAlias = BarHoverlabelFontDict


class TreemapPathbarDict(TypedDict, total=False):
    edgeshape: Literal[">", "<", "|", "/", "\\"] | None
    side: Literal["top", "bottom"] | None
    textfont: _go.treemap.pathbar.Textfont | TreemapPathbarTextfontDict | None
    thickness: SupportsFloat | None
    visible: bool | None


TreemapPathbarTextfontDict: TypeAlias = BarHoverlabelFontDict


TreemapRootDict: TypeAlias = BarSelectedTextfontDict


TreemapTextfontDict: TypeAlias = BarHoverlabelFontDict


class TreemapTilingDict(TypedDict, total=False):
    flip: Literal["x", "y"] | str | None
    packing: (
        Literal["squarify", "binary", "dice", "slice", "slice-dice", "dice-slice"]
        | None
    )
    pad: SupportsFloat | None
    squarifyratio: SupportsFloat | None


class ViolinBoxDict(TypedDict, total=False):
    fillcolor: Color | None
    line: _go.violin.box.Line | ViolinBoxLineDict | None
    visible: bool | None
    width: SupportsFloat | None


ViolinBoxLineDict: TypeAlias = BoxLineDict


class ViolinDict(TypedDict, total=False):
    type: Literal["violin"]
    alignmentgroup: str | float | None
    bandwidth: SupportsFloat | None
    box: _go.violin.Box | ViolinBoxDict | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    fillcolor: Color | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.violin.Hoverlabel | ViolinHoverlabelDict | None
    hoveron: Literal["violins", "points", "kde", "all"] | str | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    jitter: SupportsFloat | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: _go.violin.Legendgrouptitle | ViolinLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    line: _go.violin.Line | ViolinLineDict | None
    marker: _go.violin.Marker | ViolinMarkerDict | None
    meanline: _go.violin.Meanline | ViolinMeanlineDict | None
    meta: Any
    name: str | float | None
    offsetgroup: str | float | None
    opacity: SupportsFloat | None
    orientation: Literal["v", "h"] | None
    pointpos: SupportsFloat | None
    points: Literal["all", "outliers", "suspectedoutliers", False] | None
    quartilemethod: Literal["linear", "exclusive", "inclusive"] | None
    scalegroup: str | float | None
    scalemode: Literal["width", "count"] | None
    selected: _go.violin.Selected | ViolinSelectedDict | None
    selectedpoints: Any
    showlegend: bool | None
    side: Literal["both", "positive", "negative"] | None
    span: ArrayLike[Any] | None
    spanmode: Literal["soft", "hard", "manual"] | None
    text: str | float | ArrayLike[(str | float)] | None
    uid: str | float | None
    uirevision: Any
    unselected: _go.violin.Unselected | ViolinUnselectedDict | None
    visible: Literal[True, False, "legendonly"] | None
    width: SupportsFloat | None
    x0: Any
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    xhoverformat: str | float | None
    y0: Any
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yaxis: str | None
    yhoverformat: str | float | None
    zorder: int | None


class ViolinHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.violin.hoverlabel.Font | ViolinHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


ViolinHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class ViolinLegendgrouptitleDict(TypedDict, total=False):
    font: _go.violin.legendgrouptitle.Font | ViolinLegendgrouptitleFontDict | None
    text: str | float | None


ViolinLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


ViolinLineDict: TypeAlias = BoxLineDict


class ViolinMarkerDict(TypedDict, total=False):
    angle: SupportsFloat | None
    color: Color | None
    line: _go.violin.marker.Line | ViolinMarkerLineDict | None
    opacity: SupportsFloat | None
    outliercolor: Color | None
    size: SupportsFloat | None
    symbol: str | float | None


ViolinMarkerLineDict: TypeAlias = BoxMarkerLineDict


class ViolinMeanlineDict(TypedDict, total=False):
    color: Color | None
    visible: bool | None
    width: SupportsFloat | None


class ViolinSelectedDict(TypedDict, total=False):
    marker: _go.violin.selected.Marker | ViolinSelectedMarkerDict | None


ViolinSelectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


class ViolinUnselectedDict(TypedDict, total=False):
    marker: _go.violin.unselected.Marker | ViolinUnselectedMarkerDict | None


ViolinUnselectedMarkerDict: TypeAlias = BoxSelectedMarkerDict


class VolumeCapsDict(TypedDict, total=False):
    x: _go.volume.caps.X | VolumeCapsXDict | None
    y: _go.volume.caps.Y | VolumeCapsYDict | None
    z: _go.volume.caps.Z | VolumeCapsZDict | None


VolumeCapsXDict: TypeAlias = IsosurfaceCapsXDict


VolumeCapsYDict: TypeAlias = IsosurfaceCapsXDict


VolumeCapsZDict: TypeAlias = IsosurfaceCapsXDict


class VolumeColorBarDict(TypedDict, total=False):
    bgcolor: Color | None
    bordercolor: Color | None
    borderwidth: SupportsFloat | None
    dtick: Any
    exponentformat: Literal["none", "e", "E", "power", "SI", "B", "SI extended"] | None
    labelalias: Any
    len: SupportsFloat | None
    lenmode: Literal["fraction", "pixels"] | None
    minexponent: SupportsFloat | None
    nticks: int | None
    orientation: Literal["h", "v"] | None
    outlinecolor: Color | None
    outlinewidth: SupportsFloat | None
    separatethousands: bool | None
    showexponent: Literal["all", "first", "last", "none"] | None
    showticklabels: bool | None
    showtickprefix: Literal["all", "first", "last", "none"] | None
    showticksuffix: Literal["all", "first", "last", "none"] | None
    thickness: SupportsFloat | None
    thicknessmode: Literal["fraction", "pixels"] | None
    tick0: Any
    tickangle: SupportsFloat | None
    tickcolor: Color | None
    tickfont: _go.volume.colorbar.Tickfont | VolumeColorBarTickfontDict | None
    tickformat: str | float | None
    tickformatstopdefaults: (
        _go.volume.colorbar.Tickformatstop | VolumeColorBarTickformatstopDict | None
    )
    tickformatstops: (
        Sequence[_go.volume.colorbar.Tickformatstop | VolumeColorBarTickformatstopDict]
        | None
    )
    ticklabeloverflow: Literal["allow", "hide past div", "hide past domain"] | None
    ticklabelposition: (
        Literal[
            "outside",
            "inside",
            "outside top",
            "inside top",
            "outside left",
            "inside left",
            "outside right",
            "inside right",
            "outside bottom",
            "inside bottom",
        ]
        | None
    )
    ticklabelstep: int | None
    ticklen: SupportsFloat | None
    tickmode: Literal["auto", "linear", "array"] | None
    tickprefix: str | float | None
    ticks: Literal["outside", "inside", ""] | None
    ticksuffix: str | float | None
    ticktext: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickvals: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    tickwidth: SupportsFloat | None
    title: _go.volume.colorbar.Title | VolumeColorBarTitleDict | str | float | None
    x: SupportsFloat | None
    xanchor: Literal["left", "center", "right"] | None
    xpad: SupportsFloat | None
    xref: Literal["container", "paper"] | None
    y: SupportsFloat | None
    yanchor: Literal["top", "middle", "bottom"] | None
    ypad: SupportsFloat | None
    yref: Literal["container", "paper"] | None


VolumeColorBarTickfontDict: TypeAlias = BarLegendgrouptitleFontDict


VolumeColorBarTickformatstopDict: TypeAlias = BarMarkerColorBarTickformatstopDict


class VolumeColorBarTitleDict(TypedDict, total=False):
    font: _go.volume.colorbar.title.Font | VolumeColorBarTitleFontDict | None
    side: Literal["right", "top", "bottom"] | None
    text: str | float | None


VolumeColorBarTitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


VolumeContourDict: TypeAlias = IsosurfaceContourDict


class VolumeDict(TypedDict, total=False):
    type: Literal["volume"]
    autocolorscale: bool | None
    caps: _go.volume.Caps | VolumeCapsDict | None
    cauto: bool | None
    cmax: SupportsFloat | None
    cmid: SupportsFloat | None
    cmin: SupportsFloat | None
    coloraxis: str | None
    colorbar: _go.volume.ColorBar | VolumeColorBarDict | None
    colorscale: Colorscale | None
    contour: _go.volume.Contour | VolumeContourDict | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    flatshading: bool | None
    hoverinfo: (
        Literal["x", "y", "z", "text", "name", "all", "none", "skip"]
        | str
        | ArrayLike[
            (Literal["x", "y", "z", "text", "name", "all", "none", "skip"] | str)
        ]
        | None
    )
    hoverlabel: _go.volume.Hoverlabel | VolumeHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    isomax: SupportsFloat | None
    isomin: SupportsFloat | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: _go.volume.Legendgrouptitle | VolumeLegendgrouptitleDict | None
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    lighting: _go.volume.Lighting | VolumeLightingDict | None
    lightposition: _go.volume.Lightposition | VolumeLightpositionDict | None
    meta: Any
    name: str | float | None
    opacity: SupportsFloat | None
    opacityscale: Any
    reversescale: bool | None
    scene: str | None
    showlegend: bool | None
    showscale: bool | None
    slices: _go.volume.Slices | VolumeSlicesDict | None
    spaceframe: _go.volume.Spaceframe | VolumeSpaceframeDict | None
    surface: _go.volume.Surface | VolumeSurfaceDict | None
    text: str | float | ArrayLike[(str | float)] | None
    uid: str | float | None
    uirevision: Any
    value: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    valuehoverformat: str | float | None
    visible: Literal[True, False, "legendonly"] | None
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xhoverformat: str | float | None
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yhoverformat: str | float | None
    z: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    zhoverformat: str | float | None


class VolumeHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.volume.hoverlabel.Font | VolumeHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


VolumeHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class VolumeLegendgrouptitleDict(TypedDict, total=False):
    font: _go.volume.legendgrouptitle.Font | VolumeLegendgrouptitleFontDict | None
    text: str | float | None


VolumeLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


VolumeLightingDict: TypeAlias = ConeLightingDict


VolumeLightpositionDict: TypeAlias = ConeLightpositionDict


class VolumeSlicesDict(TypedDict, total=False):
    x: _go.volume.slices.X | VolumeSlicesXDict | None
    y: _go.volume.slices.Y | VolumeSlicesYDict | None
    z: _go.volume.slices.Z | VolumeSlicesZDict | None


VolumeSlicesXDict: TypeAlias = IsosurfaceSlicesXDict


VolumeSlicesYDict: TypeAlias = IsosurfaceSlicesXDict


VolumeSlicesZDict: TypeAlias = IsosurfaceSlicesXDict


VolumeSpaceframeDict: TypeAlias = IsosurfaceCapsXDict


VolumeSurfaceDict: TypeAlias = IsosurfaceSurfaceDict


class WaterfallConnectorDict(TypedDict, total=False):
    line: _go.waterfall.connector.Line | WaterfallConnectorLineDict | None
    mode: Literal["spanning", "between"] | None
    visible: bool | None


WaterfallConnectorLineDict: TypeAlias = FunnelConnectorLineDict


class WaterfallDecreasingDict(TypedDict, total=False):
    marker: _go.waterfall.decreasing.Marker | WaterfallDecreasingMarkerDict | None


class WaterfallDecreasingMarkerDict(TypedDict, total=False):
    color: Color | None
    line: (
        _go.waterfall.decreasing.marker.Line | WaterfallDecreasingMarkerLineDict | None
    )


WaterfallDecreasingMarkerLineDict: TypeAlias = BoxLineDict


class WaterfallDict(TypedDict, total=False):
    type: Literal["waterfall"]
    alignmentgroup: str | float | None
    base: SupportsFloat | None
    cliponaxis: bool | None
    connector: _go.waterfall.Connector | WaterfallConnectorDict | None
    constraintext: Literal["inside", "outside", "both", "none"] | None
    customdata: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    decreasing: _go.waterfall.Decreasing | WaterfallDecreasingDict | None
    dx: SupportsFloat | None
    dy: SupportsFloat | None
    hoverinfo: (
        Literal[
            "name", "x", "y", "text", "initial", "delta", "final", "all", "none", "skip"
        ]
        | str
        | ArrayLike[
            (
                Literal[
                    "name",
                    "x",
                    "y",
                    "text",
                    "initial",
                    "delta",
                    "final",
                    "all",
                    "none",
                    "skip",
                ]
                | str
            )
        ]
        | None
    )
    hoverlabel: _go.waterfall.Hoverlabel | WaterfallHoverlabelDict | None
    hovertemplate: str | float | ArrayLike[(str | float)] | None
    hovertemplatefallback: Any
    hovertext: str | float | ArrayLike[(str | float)] | None
    ids: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    increasing: _go.waterfall.Increasing | WaterfallIncreasingDict | None
    insidetextanchor: Literal["end", "middle", "start"] | None
    insidetextfont: _go.waterfall.Insidetextfont | WaterfallInsidetextfontDict | None
    legend: str | None
    legendgroup: str | float | None
    legendgrouptitle: (
        _go.waterfall.Legendgrouptitle | WaterfallLegendgrouptitleDict | None
    )
    legendrank: SupportsFloat | None
    legendwidth: SupportsFloat | None
    measure: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    meta: Any
    name: str | float | None
    offset: SupportsFloat | ArrayLike[SupportsFloat] | None
    offsetgroup: str | float | None
    opacity: SupportsFloat | None
    orientation: Literal["v", "h"] | None
    outsidetextfont: _go.waterfall.Outsidetextfont | WaterfallOutsidetextfontDict | None
    selectedpoints: Any
    showlegend: bool | None
    text: str | float | ArrayLike[(str | float)] | None
    textangle: SupportsFloat | None
    textfont: _go.waterfall.Textfont | WaterfallTextfontDict | None
    textinfo: Literal["label", "text", "initial", "delta", "final", "none"] | str | None
    textposition: (
        Literal["inside", "outside", "auto", "none"]
        | ArrayLike[Literal["inside", "outside", "auto", "none"]]
        | None
    )
    texttemplate: str | float | ArrayLike[(str | float)] | None
    texttemplatefallback: Any
    totals: _go.waterfall.Totals | WaterfallTotalsDict | None
    uid: str | float | None
    uirevision: Any
    visible: Literal[True, False, "legendonly"] | None
    width: SupportsFloat | ArrayLike[SupportsFloat] | None
    x0: Any
    x: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    xaxis: str | None
    xhoverformat: str | float | None
    xperiod0: Any
    xperiod: Any
    xperiodalignment: Literal["start", "middle", "end"] | None
    y0: Any
    y: ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]] | None
    yaxis: str | None
    yhoverformat: str | float | None
    yperiod0: Any
    yperiod: Any
    yperiodalignment: Literal["start", "middle", "end"] | None
    zorder: int | None


class WaterfallHoverlabelDict(TypedDict, total=False):
    align: (
        Literal["left", "right", "auto"]
        | ArrayLike[Literal["left", "right", "auto"]]
        | None
    )
    bgcolor: Color | ArrayLike[Color] | None
    bordercolor: Color | ArrayLike[Color] | None
    font: _go.waterfall.hoverlabel.Font | WaterfallHoverlabelFontDict | None
    namelength: int | ArrayLike[int] | None
    showarrow: bool | None


WaterfallHoverlabelFontDict: TypeAlias = BarHoverlabelFontDict


class WaterfallIncreasingDict(TypedDict, total=False):
    marker: _go.waterfall.increasing.Marker | WaterfallIncreasingMarkerDict | None


class WaterfallIncreasingMarkerDict(TypedDict, total=False):
    color: Color | None
    line: (
        _go.waterfall.increasing.marker.Line | WaterfallIncreasingMarkerLineDict | None
    )


WaterfallIncreasingMarkerLineDict: TypeAlias = BoxLineDict


WaterfallInsidetextfontDict: TypeAlias = BarHoverlabelFontDict


class WaterfallLegendgrouptitleDict(TypedDict, total=False):
    font: _go.waterfall.legendgrouptitle.Font | WaterfallLegendgrouptitleFontDict | None
    text: str | float | None


WaterfallLegendgrouptitleFontDict: TypeAlias = BarLegendgrouptitleFontDict


WaterfallOutsidetextfontDict: TypeAlias = BarHoverlabelFontDict


WaterfallTextfontDict: TypeAlias = BarHoverlabelFontDict


class WaterfallTotalsDict(TypedDict, total=False):
    marker: _go.waterfall.totals.Marker | WaterfallTotalsMarkerDict | None


class WaterfallTotalsMarkerDict(TypedDict, total=False):
    color: Color | None
    line: _go.waterfall.totals.marker.Line | WaterfallTotalsMarkerLineDict | None


WaterfallTotalsMarkerLineDict: TypeAlias = BoxLineDict


class FigureDict(TypedDict, total=False):
    data: Sequence[Trace | TraceDict] | None
    layout: _go.Layout | LayoutDict | None
    frames: Sequence[_go.Frame | FrameDict] | None
    _grid_str: str | None
    _grid_ref: Sequence[Sequence[Sequence[object]]] | None
