package main
import (
 "fmt"
 "reflect"
)
func double(n int) int { return n * 2 }
func main() {
 t := reflect.StructOf([]reflect.StructField{{Name:"Reading",Type:reflect.TypeOf(int(0))}})
 record := reflect.New(t).Elem()
 record.Field(0).SetInt(21)
 result := reflect.ValueOf(double).Call([]reflect.Value{record.Field(0)})[0]
 fmt.Println(result.Int())
}
