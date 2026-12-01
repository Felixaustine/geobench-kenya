// Sample nine WorldCover classes across Kenya on a 100 m grid.
var kenya = ee.FeatureCollection('FAO/GAUL/2015/level0').filter(ee.Filter.eq('ADM0_NAME','Kenya')).geometry();
var labels = ee.ImageCollection('ESA/WorldCover/v200').first().select('Map').rename('label');
var codes = [10,20,30,40,50,60,80,90,95];
var names = ee.Dictionary({'10':'Tree cover','20':'Shrubland','30':'Grassland','40':'Cropland','50':'Built-up','60':'Bare / sparse vegetation','80':'Permanent water bodies','90':'Herbaceous wetland','95':'Mangroves'});
labels = labels.updateMask(labels.remap(codes,[1,1,1,1,1,1,1,1,1],0));
var samples = labels.stratifiedSample({numPoints:300,classBand:'label',region:kenya,scale:100,projection:ee.Projection('EPSG:4326'),seed:42,dropNulls:true,tileScale:8,geometries:true});
samples = samples.map(function(f){
  var xy = f.geometry().transform('EPSG:4326',1).coordinates();
  return f.set({sample_id:ee.String('KEN_2021_').cat(ee.String(f.id())),class_name:names.get(ee.Number(f.get('label')).format('%d')),longitude:xy.get(0),latitude:xy.get(1),year:2021});
});
Export.table.toDrive({collection:samples,description:'geobench_kenya_reference_2021',folder:'GeoBench_Kenya',fileNamePrefix:'geobench_kenya_reference_2021',fileFormat:'CSV',selectors:['sample_id','label','class_name','longitude','latitude','year']});
