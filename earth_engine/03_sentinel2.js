// Annual median reflectance, processed in 16 regional cells.
var samples = ee.FeatureCollection('projects/geobench-kenya/assets/geobench_kenya_reference_2021');
var kenya = ee.FeatureCollection('FAO/GAUL/2015/level0').filter(ee.Filter.eq('ADM0_NAME','Kenya')).geometry();
var bands=['B2','B3','B4','B5','B6','B7','B8','B8A','B11','B12'];
var sentinel=ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED').filterDate('2021-01-01','2022-01-01').filterBounds(kenya).map(function(im){
  var scl=im.select('SCL');
  return im.select(bands).updateMask(scl.eq(4).or(scl.eq(5)).or(scl.eq(6))).multiply(0.0001).toFloat().copyProperties(im,['system:time_start']);
});
var points=samples.map(function(f){
  var xy=f.geometry().transform('EPSG:4326',1).coordinates();
  var col=ee.Number(xy.get(0)).subtract(33).divide(2.5).floor();
  var row=ee.Number(xy.get(1)).add(5).divide(2.5).floor();
  return f.set('region_id',row.multiply(4).add(col));
});
var results=ee.FeatureCollection(ee.List.sequence(0,15).map(function(id){
  id=ee.Number(id);
  var subset=points.filter(ee.Filter.eq('region_id',id));
  var x=id.mod(4).multiply(2.5).add(33);
  var y=id.divide(4).floor().multiply(2.5).subtract(5);
  var region=ee.Geometry.Rectangle(ee.List([x,y,x.add(2.5),y.add(2.5)]),'EPSG:4326',false);
  var extracted=sentinel.filterBounds(region).median().select(bands).reduceRegions({collection:subset,reducer:ee.Reducer.first(),scale:20,crs:'EPSG:4326',tileScale:8});
  return ee.FeatureCollection(ee.Algorithms.If(subset.size().gt(0),extracted,ee.FeatureCollection([])));
})).flatten().map(function(f){var xy=f.geometry().transform('EPSG:4326',1).coordinates();return f.set({longitude:xy.get(0),latitude:xy.get(1)});});
Export.table.toDrive({collection:results,description:'geobench_kenya_sentinel2_2021',folder:'GeoBench_Kenya',fileNamePrefix:'geobench_kenya_sentinel2_2021',fileFormat:'CSV',selectors:['sample_id','label','class_name','longitude','latitude','year'].concat(bands)});
