import Foundation
import Vision
import ImageIO
let args=CommandLine.arguments, source=URL(fileURLWithPath:CommandLine.arguments[1]),out=URL(fileURLWithPath:CommandLine.arguments[2],isDirectory:true)
try FileManager.default.createDirectory(at:out,withIntermediateDirectories:true)
var isDir:ObjCBool=false
_ = FileManager.default.fileExists(atPath:source.path,isDirectory:&isDir)
let urls = isDir.boolValue ? try FileManager.default.contentsOfDirectory(at:source,includingPropertiesForKeys:nil).filter{$0.pathExtension.lowercased()=="jpg"}.sorted{$0.lastPathComponent<$1.lastPathComponent} : [source]
for (i,url) in urls.enumerated() {
 try autoreleasepool {
  let imageSource=CGImageSourceCreateWithURL(url as CFURL,nil)!, image=CGImageSourceCreateImageAtIndex(imageSource,0,nil)!
  var text=""
  for y in stride(from:0,to:image.height,by:1000) {
   for x in stride(from:0,to:image.width,by:1000) {
    try autoreleasepool {
     let rect=CGRect(x:x,y:y,width:min(1600,image.width-x),height:min(1400,image.height-y))
     let tile=image.cropping(to:rect)!
     let request=VNRecognizeTextRequest();request.recognitionLevel = .accurate;request.recognitionLanguages=["en-US"];request.usesLanguageCorrection=false
     try VNImageRequestHandler(cgImage:tile,options:[:]).perform([request])
     let lines=(request.results ?? []).compactMap { $0.topCandidates(1).first?.string }
     let block=lines.joined(separator:"\n")
     text += "\n[TILE x=\(x) y=\(y)]\n"+block+"\n"
     let compact=block.lowercased().filter{$0.isLetter || $0.isNumber}
     if compact.contains("1066viabaja") { print("TARGET \(url.lastPathComponent) x=\(x) y=\(y)");fflush(stdout) }
    }
   }
  }
  try text.write(to:out.appendingPathComponent(url.deletingPathExtension().lastPathComponent+".txt"),atomically:true,encoding:.utf8)
  print("\(i+1)/\(urls.count) \(url.lastPathComponent): \(text.count) characters");fflush(stdout)
 }
}
