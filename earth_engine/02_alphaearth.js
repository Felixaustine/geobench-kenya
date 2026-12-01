// Replace the asset ID with your uploaded reference table.
var samples = ee.FeatureCollection('projects/geobench-kenya/assets/geobench_kenya_reference_2021');
var kenya = ee.FeatureCollection('FAO/GAUL/2015/level0').filter(ee.Filter.eq('ADM0_NAME','Kenya')).geometry();
var bands = [];
for (var i=0;i<64;i++) bands.push('A'+('0'+i).slice(-2));
var embeddings = ee.ImageCollection('GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL').filterDate('2021-01-01','2022-01-01').filterBounds(kenya).select(bands).mosaic();
var extracted = embeddings.sampleRegions({collection:samples,properties:['sample_id','label','class_name','year'],scale:10,projection:ee.Projection('EPSG:4326'),tileScale:8,geometries:true});
extracted = extracted.map(function(f){var xy=f.geometry().coordinates();return f.set({longitude:xy.get(0),latitude:xy.get(1)});});
Export.table.toDrive({collection:extracted,description:'geobench_kenya_alphaearth_2021',folder:'GeoBench_Kenya',fileNamePrefix:'geobench_kenya_alphaearth_2021',fileFormat:'CSV',selectors:['sample_id','label','class_name','longitude','latitude','year'].concat(bands)});
