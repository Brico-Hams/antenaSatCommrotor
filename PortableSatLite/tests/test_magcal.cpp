#include "satcore.h"
#include <stdio.h>
#include <stdlib.h>
using namespace satcore;
static int fails = 0;
#define CHECK(c) do { if (!(c)) { printf("FAIL line %d: %s\n", __LINE__, #c); fails++; } } while (0)
int main() {
  V3 off{7, 8, 9};
  CHECK(!mag_hard_iron({1e9,1e9,1e9}, {-1e9,-1e9,-1e9}, off));              // untouched inverted sentinels
  CHECK(!mag_hard_iron({5,5,5}, {5,5,5}, off));                              // stationary
  CHECK(!mag_hard_iron({-10,-20,3}, {30,40,3}, off));                        // flat: zero span on z
  CHECK(!mag_hard_iron({-10,-20,-30}, {10,20,NAN}, off));                    // non-finite
  CHECK(!mag_hard_iron({-10,-20,-30}, {10,20,-INFINITY}, off));
  CHECK(off.x == 7 && off.y == 8 && off.z == 9);                             // rejected input leaves the previous offsets alone
  CHECK(mag_hard_iron({-10,-20,-30}, {30,40,50}, off));
  CHECK(off.x == 10 && off.y == 10 && off.z == 10);
  CHECK(mag_hard_iron({1,2,3}, {1.001,2.001,3.001}, off));                   // any positive span is accepted (no invented threshold)
  if (!fails) printf("magcal ok\n");
  return fails ? 1 : 0;
}
